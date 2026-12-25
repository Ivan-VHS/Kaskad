#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#define WINVER 0x0603
#define _WIN32_WINNT 0x0603
#include <windows.h>
#include <windowsx.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>
#include <ctype.h>

#include "kaskad/claim_graph.h"
#include "kaskad/claim_graph_view.h"

#define KG_VIEW_CLASS L"KaskadClaimDependencyGraphView"
#define KG_VIEW_MAX_JSON (1024u * 1024u)
enum { ID_FILTER=7101, ID_LIST=7102, ID_INSPECTOR=7103, ID_STATUS=7104 };
enum { PAGE_GRAPH=0, PAGE_CLAIMS, PAGE_SOURCES, PAGE_VALIDATION };

typedef struct hit_card { RECT bounds; int node_index; } hit_card;
static HWND g_window, g_filter, g_list, g_inspector, g_status;
static kg_claim_graph g_graph;
static int g_selected=-1, g_page=PAGE_GRAPH, g_loading;
static hit_card g_cards[24];
static size_t g_card_count;
static HFONT g_font, g_heading, g_mono;
static HBRUSH g_header_brush, g_sidebar_brush, g_canvas_brush, g_panel_brush, g_input_brush;

static const COLORREF C_HEADER=RGB(16,20,24), C_SIDEBAR=RGB(23,28,33);
static const COLORREF C_CANVAS=RGB(250,251,252), C_PANEL=RGB(245,246,247);
static const COLORREF C_TEXT=RGB(28,34,39), C_MUTED=RGB(100,110,118);
static const COLORREF C_LINE=RGB(218,222,225), C_ACCENT=RGB(255,230,0);
static const COLORREF C_GREEN=RGB(72,135,106), C_RED=RGB(165,70,70);

static void set_status(const wchar_t *text)
{
    if(g_status!=NULL) SetWindowTextW(g_status,text!=NULL?text:L"");
}

static int read_graph_file(const wchar_t *path,char **out,size_t *bytes)
{
    HANDLE file; LARGE_INTEGER size; char *buffer; size_t offset=0u;
    if(path==NULL||out==NULL||bytes==NULL)return 0;
    *out=NULL;*bytes=0u;
    file=CreateFileW(path,GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE|FILE_SHARE_DELETE,
        NULL,OPEN_EXISTING,FILE_ATTRIBUTE_NORMAL,NULL);
    if(file==INVALID_HANDLE_VALUE)return 0;
    if(!GetFileSizeEx(file,&size)||size.QuadPart<=0||(unsigned long long)size.QuadPart>KG_VIEW_MAX_JSON){CloseHandle(file);return 0;}
    buffer=(char*)malloc((size_t)size.QuadPart+1u);
    if(buffer==NULL){CloseHandle(file);return 0;}
    while(offset<(size_t)size.QuadPart){
        DWORD received=0u;
        DWORD request=(DWORD)((size_t)size.QuadPart-offset>128u*1024u?128u*1024u:(size_t)size.QuadPart-offset);
        if(!ReadFile(file,buffer+offset,request,&received,NULL)||received==0u){free(buffer);CloseHandle(file);return 0;}
        offset+=(size_t)received;
    }
    CloseHandle(file);buffer[offset]='\0';*out=buffer;*bytes=offset;return 1;
}

static void set_utf8(HWND control,const char *text)
{
    int required; wchar_t *wide;
    if(control==NULL||text==NULL)return;
    required=MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,text,-1,NULL,0);
    if(required<=0){SetWindowTextW(control,L"Source metadata is not valid UTF-8.");return;}
    wide=(wchar_t*)malloc((size_t)required*sizeof(wchar_t));
    if(wide==NULL){SetWindowTextW(control,L"Insufficient memory.");return;}
    if(MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,text,-1,wide,required)>0)SetWindowTextW(control,wide);
    free(wide);
}

static int contains_folded(const char *source,const char *query)
{
    size_t i,j;
    if(query==NULL||query[0]=='\0')return 1;
    if(source==NULL)return 0;
    for(i=0u;source[i]!='\0';++i){
        for(j=0u;query[j]!='\0'&&source[i+j]!='\0';++j)
            if(tolower((unsigned char)source[i+j])!=tolower((unsigned char)query[j]))break;
        if(query[j]=='\0')return 1;
    }
    return 0;
}

static void read_filter(char *out,size_t cap)
{
    wchar_t wide[256]; int converted;
    if(out==NULL||cap==0u)return;out[0]='\0';
    if(g_filter==NULL)return;
    GetWindowTextW(g_filter,wide,(int)(sizeof(wide)/sizeof(wide[0])));
    converted=WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,wide,-1,out,(int)cap,NULL,NULL);
    if(converted<=0)out[0]='\0';
}

static void populate_list(void)
{
    char query[256];size_t i;
    if(g_list==NULL)return;
    read_filter(query,sizeof(query));g_loading=1;
    SendMessageW(g_list,LB_RESETCONTENT,0,0);
    for(i=0u;i<g_graph.node_count;++i){
        const kg_claim_node *n=&g_graph.nodes[i];
        wchar_t wide[96];
        if(!contains_folded(n->id,query)&&!contains_folded(n->kind,query)&&
           !contains_folded(n->evidence_status,query)&&!contains_folded(n->source,query))continue;
        if(MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,n->id,-1,wide,(int)(sizeof(wide)/sizeof(wide[0])))>0){
            LRESULT row=SendMessageW(g_list,LB_ADDSTRING,0,(LPARAM)wide);
            if(row!=LB_ERR&&row!=LB_ERRSPACE)SendMessageW(g_list,LB_SETITEMDATA,(WPARAM)row,(LPARAM)i);
        }
    }
    g_loading=0;
    for(i=0u;i<(size_t)SendMessageW(g_list,LB_GETCOUNT,0,0);++i){
        LRESULT id=SendMessageW(g_list,LB_GETITEMDATA,(WPARAM)i,0);
        if(id==g_selected){SendMessageW(g_list,LB_SETCURSEL,(WPARAM)i,0);break;}
    }
}

static void update_inspector(void)
{
    char report[8192];size_t used=0u,i,shown_in=0u,shown_out=0u;const kg_claim_node *n;
    if(g_inspector==NULL||g_selected<0||(size_t)g_selected>=g_graph.node_count)return;
    n=&g_graph.nodes[(size_t)g_selected];report[0]='\0';
#define APPEND(...) do{int amount=snprintf(report+used,sizeof(report)-used,__VA_ARGS__);if(amount>0&&(size_t)amount<sizeof(report)-used)used+=(size_t)amount;}while(0)
    APPEND("CLAIM INSPECTOR\r\n\r\nID\r\n%s\r\n\r\nKind\r\n%s\r\n\r\nEvidence status\r\n%s\r\n\r\nSource\r\n%s\r\n\r\nRecorded proof reference\r\n%s\r\n\r\nSTRUCTURE\r\nDependencies: %lu\r\nDependents: %lu\r\nTopological position: %lu / %lu\r\n\r\n",
        n->id,n->kind,n->evidence_status,n->source,n->proof_reference,
        (unsigned long)n->dependency_count,(unsigned long)n->dependent_count,
        (unsigned long)n->topological_rank,(unsigned long)g_graph.node_count);
    APPEND("DEPENDS ON\r\n");
    for(i=0u;i<g_graph.edge_count&&shown_in<16u;++i)if(g_graph.edges[i].to_index==(uint16_t)g_selected){
        APPEND("  %s\r\n",g_graph.nodes[g_graph.edges[i].from_index].id);++shown_in;}
    if(shown_in==0u)APPEND("  None recorded\r\n");
    if((size_t)n->dependency_count>shown_in)APPEND("  + %lu more\r\n",(unsigned long)((size_t)n->dependency_count-shown_in));
    APPEND("\r\nUSED BY\r\n");
    for(i=0u;i<g_graph.edge_count&&shown_out<16u;++i)if(g_graph.edges[i].from_index==(uint16_t)g_selected){
        APPEND("  %s\r\n",g_graph.nodes[g_graph.edges[i].to_index].id);++shown_out;}
    if(shown_out==0u)APPEND("  None recorded\r\n");
    if((size_t)n->dependent_count>shown_out)APPEND("  + %lu more\r\n",(unsigned long)((size_t)n->dependent_count-shown_out));
    APPEND("\r\nBOUNDARY\r\nThese are registry dependency references. The record does not assert a theorem's truth or proof validity.");
#undef APPEND
    set_utf8(g_inspector,report);
}

static void select_node(int index)
{
    wchar_t message[160],id[80]=L"";
    if(index<0||(size_t)index>=g_graph.node_count)return;
    g_selected=index;update_inspector();
    MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,g_graph.nodes[(size_t)index].id,-1,id,(int)(sizeof(id)/sizeof(id[0])));
    (void)swprintf(message,sizeof(message)/sizeof(message[0]),L"Selected %ls · stored evidence status unchanged",id);
    set_status(message);if(g_window!=NULL)InvalidateRect(g_window,NULL,FALSE);
}

static void draw_text(HDC dc,int x,int y,const wchar_t *text,COLORREF color,HFONT font)
{
    HFONT old=(HFONT)SelectObject(dc,font);SetBkMode(dc,TRANSPARENT);SetTextColor(dc,color);
    TextOutW(dc,x,y,text,(int)wcslen(text));SelectObject(dc,old);
}

static void draw_card(HDC dc,RECT r,int index,int selected,const wchar_t *role)
{
    wchar_t id[96]=L"",kind[64]=L"";
    HBRUSH brush=CreateSolidBrush(selected?RGB(255,249,211):RGB(255,255,255));
    HPEN pen=CreatePen(PS_SOLID,selected?3:1,selected?C_ACCENT:C_LINE);
    HGDIOBJ oldpen=SelectObject(dc,pen),oldbrush=SelectObject(dc,brush);
    RoundRect(dc,r.left,r.top,r.right,r.bottom,10,10);
    SelectObject(dc,oldpen);SelectObject(dc,oldbrush);DeleteObject(pen);DeleteObject(brush);
    MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,g_graph.nodes[(size_t)index].id,-1,id,(int)(sizeof(id)/sizeof(id[0])));
    MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,g_graph.nodes[(size_t)index].kind,-1,kind,(int)(sizeof(kind)/sizeof(kind[0])));
    draw_text(dc,r.left+12,r.top+12,id,C_TEXT,g_heading);
    draw_text(dc,r.left+12,r.top+39,role!=NULL?role:kind,C_MUTED,g_font);
}

static void add_card(int index,RECT r)
{
    if(g_card_count<sizeof(g_cards)/sizeof(g_cards[0])){g_cards[g_card_count].bounds=r;g_cards[g_card_count].node_index=index;++g_card_count;}
}

static void draw_graph(HDC dc,RECT canvas)
{
    int deps[8],uses[8],cx=(canvas.left+canvas.right)/2,cy=(canvas.top+canvas.bottom)/2;
    int selected=g_selected;size_t nd=0u,nu=0u,i;RECT center;
    if(selected<0||(size_t)selected>=g_graph.node_count)return;
    for(i=0u;i<g_graph.edge_count;++i){
        if(g_graph.edges[i].to_index==(uint16_t)selected&&nd<8u)deps[nd++]=(int)g_graph.edges[i].from_index;
        if(g_graph.edges[i].from_index==(uint16_t)selected&&nu<8u)uses[nu++]=(int)g_graph.edges[i].to_index;
    }
    draw_text(dc,canvas.left+20,canvas.top+18,L"DIRECT REFERENCES  /  FROM = DEPENDENCY  ·  TO = DEPENDENT",C_MUTED,g_heading);
    center.left=cx-108;center.right=cx+108;center.top=cy-38;center.bottom=cy+38;
    for(i=0u;i<nd;++i){
        int y=cy+((int)i-((int)nd-1)/2)*104;RECT card={canvas.left+20,y-38,canvas.left+236,y+38};
        HPEN pen=CreatePen(PS_SOLID,2,RGB(130,140,146));HGDIOBJ old=SelectObject(dc,pen);
        MoveToEx(dc,card.right,y,NULL);LineTo(dc,center.left,cy);SelectObject(dc,old);DeleteObject(pen);
        draw_card(dc,card,deps[i],0,L"Direct dependency");add_card(deps[i],card);
    }
    for(i=0u;i<nu;++i){
        int y=cy+((int)i-((int)nu-1)/2)*104;RECT card={canvas.right-236,y-38,canvas.right-20,y+38};
        HPEN pen=CreatePen(PS_SOLID,2,RGB(130,140,146));HGDIOBJ old=SelectObject(dc,pen);
        MoveToEx(dc,center.right,cy,NULL);LineTo(dc,card.left,y);SelectObject(dc,old);DeleteObject(pen);
        draw_card(dc,card,uses[i],0,L"Direct dependent");add_card(uses[i],card);
    }
    draw_card(dc,center,selected,1,L"Selected claim");add_card(selected,center);
    draw_text(dc,canvas.left+20,canvas.bottom-44,L"Edge type: registry_dependency_reference · Select a card to navigate",C_MUTED,g_font);
    if(g_graph.nodes[(size_t)selected].dependency_count>nd||g_graph.nodes[(size_t)selected].dependent_count>nu){
        wchar_t more[180];(void)swprintf(more,sizeof(more)/sizeof(more[0]),
            L"Showing 8 references per side · %lu incoming / %lu outgoing",
            (unsigned long)g_graph.nodes[(size_t)selected].dependency_count,
            (unsigned long)g_graph.nodes[(size_t)selected].dependent_count);
        draw_text(dc,canvas.left+20,canvas.bottom-22,more,C_MUTED,g_font);
    }
}

static void draw_claims(HDC dc,RECT canvas)
{
    static const char *statuses[]={"definition","proof_written_pending_independent_review","classical_specialization_pending_independent_review","catalogue_integrity_pending_ci","open_hypothesis","application_model_not_theorem","counterexample"};
    size_t i;wchar_t label[160],count_text[32];
    draw_text(dc,canvas.left+28,canvas.top+24,L"EVIDENCE STATUS DISTRIBUTION",C_TEXT,g_heading);
    for(i=0u;i<sizeof(statuses)/sizeof(statuses[0]);++i){
        size_t count=kg_claim_graph_count_status(&g_graph,statuses[i]);int y=canvas.top+80+(int)i*56;
        int barmax=canvas.right-canvas.left-170;int barwidth=(int)((double)count/(double)g_graph.node_count*(double)barmax);
        RECT track={canvas.left+28,y+22,canvas.left+28+barmax,y+36},bar=track;
        HBRUSH trackbrush=CreateSolidBrush(RGB(228,232,235)),barbrush=CreateSolidBrush(C_GREEN);
        bar.right=bar.left+barwidth;FillRect(dc,&track,trackbrush);FillRect(dc,&bar,barbrush);
        DeleteObject(trackbrush);DeleteObject(barbrush);
        MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,statuses[i],-1,label,(int)(sizeof(label)/sizeof(label[0])));
        draw_text(dc,canvas.left+28,y,label,C_TEXT,g_font);
        (void)swprintf(count_text,sizeof(count_text)/sizeof(count_text[0]),L"%lu",(unsigned long)count);
        draw_text(dc,canvas.right-72,y,count_text,C_TEXT,g_heading);
    }
    draw_text(dc,canvas.left+28,canvas.bottom-36,L"Counts are calculated from stored evidence_status values; no status is inferred or promoted.",C_MUTED,g_font);
}

static size_t unique_source_count(void)
{
    size_t i,j,n=0u;
    for(i=0u;i<g_graph.node_count;++i){int seen=0;for(j=0u;j<i;++j)if(strcmp(g_graph.nodes[i].source,g_graph.nodes[j].source)==0){seen=1;break;}if(!seen)++n;}
    return n;
}

static void draw_sources(HDC dc,RECT canvas)
{
    size_t i,j;int y=canvas.top+86;wchar_t line[512];
    draw_text(dc,canvas.left+28,canvas.top+24,L"SOURCE RECORDS REFERENCED BY CLAIMS",C_TEXT,g_heading);
    (void)swprintf(line,sizeof(line)/sizeof(line[0]),L"Unique source paths: %lu",(unsigned long)unique_source_count());
    draw_text(dc,canvas.left+28,canvas.top+52,line,C_MUTED,g_font);
    for(i=0u;i<g_graph.node_count&&y<canvas.bottom-110;++i){
        int seen=0;for(j=0u;j<i;++j)if(strcmp(g_graph.nodes[i].source,g_graph.nodes[j].source)==0){seen=1;break;}
        if(seen)continue;
        MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,g_graph.nodes[i].source,-1,line,(int)(sizeof(line)/sizeof(line[0])));
        draw_text(dc,canvas.left+34,y,line,C_TEXT,g_mono);y+=28;
    }
    if(g_selected>=0){
        const kg_claim_node *n=&g_graph.nodes[(size_t)g_selected];
        draw_text(dc,canvas.left+28,canvas.bottom-84,L"SELECTED SOURCE / RECORDED PROOF REFERENCE",C_MUTED,g_heading);
        MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,n->source,-1,line,(int)(sizeof(line)/sizeof(line[0])));
        draw_text(dc,canvas.left+28,canvas.bottom-58,line,C_TEXT,g_mono);
        MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,n->proof_reference,-1,line,(int)(sizeof(line)/sizeof(line[0])));
        draw_text(dc,canvas.left+28,canvas.bottom-32,line,C_MUTED,g_font);
    }
}

static void draw_validation(HDC dc,RECT canvas)
{
    static const wchar_t *labels[]={L"Unique claim IDs",L"Dependency endpoints exist",L"Recorded graph is acyclic",L"Topological order matches edges"};
    int flags[]={g_graph.unique_node_ids,g_graph.every_edge_endpoint_exists,g_graph.acyclic,g_graph.topological_order_valid};
    size_t i;wchar_t line[256];
    draw_text(dc,canvas.left+28,canvas.top+28,L"STRUCTURAL GRAPH FLAGS",C_TEXT,g_heading);
    for(i=0u;i<4u;++i){
        (void)swprintf(line,sizeof(line)/sizeof(line[0]),L"%ls     %ls",labels[i],flags[i]?L"TRUE":L"FALSE");
        draw_text(dc,canvas.left+36,canvas.top+96+(int)i*58,line,flags[i]?C_GREEN:C_RED,g_heading);
    }
    draw_text(dc,canvas.left+28,canvas.top+356,L"THEORY VERSION",C_MUTED,g_heading);
    MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,g_graph.theory_version,-1,line,(int)(sizeof(line)/sizeof(line[0])));
    draw_text(dc,canvas.left+28,canvas.top+384,line,C_TEXT,g_mono);
    draw_text(dc,canvas.left+28,canvas.top+432,L"These flags describe graph structure only. They do not certify any theorem or proof.",C_TEXT,g_font);
    draw_text(dc,canvas.left+28,canvas.top+462,L"The graph includes only dependency references explicitly recorded in the claim registry.",C_MUTED,g_font);
}

static void layout_children(HWND window)
{
    RECT r;int w,h;
    GetClientRect(window,&r);w=r.right;h=r.bottom;
    if(w<1100||h<720)return;
    MoveWindow(g_filter,16,126,212,38,TRUE);
    MoveWindow(g_list,16,174,212,h-252,TRUE);
    MoveWindow(g_inspector,w-326,126,310,h-202,TRUE);
    MoveWindow(g_status,16,h-44,w-32,26,TRUE);
}

static void draw_window(HWND window,HDC dc)
{
    RECT client,header,left,center,right,footer;
    static const wchar_t *tabs[]={L"Graph",L"Claims",L"Sources",L"Validation"};
    int w,h,i;
    GetClientRect(window,&client);w=client.right;h=client.bottom;
    FillRect(dc,&client,g_canvas_brush);
    header=client;header.bottom=58;FillRect(dc,&header,g_header_brush);
    draw_text(dc,20,14,L"KASKAD",C_ACCENT,g_heading);
    draw_text(dc,128,18,L"CLAIM DEPENDENCY WORKSPACE  /  K3",RGB(211,219,222),g_font);
    draw_text(dc,w-238,18,L"CANONICAL DATA  ·  READ ONLY",RGB(180,196,184),g_font);
    left=client;left.top=58;left.bottom=h-52;left.right=244;FillRect(dc,&left,g_sidebar_brush);
    right=client;right.top=58;right.bottom=h-52;right.left=w-340;FillRect(dc,&right,g_panel_brush);
    footer=client;footer.top=h-52;FillRect(dc,&footer,g_header_brush);
    draw_text(dc,16,76,L"CLAIM LIBRARY",C_ACCENT,g_heading);
    draw_text(dc,w-324,76,L"INSPECTOR / SELECTED CLAIM",C_TEXT,g_heading);
    center.left=260;center.top=124;center.right=w-354;center.bottom=h-76;
    if(center.right<center.left+100)return;
    for(i=0;i<4;++i){
        RECT tab={center.left+i*106,73,center.left+i*106+96,108};
        if(i==g_page){HBRUSH b=CreateSolidBrush(C_ACCENT);FillRect(dc,&tab,b);DeleteObject(b);draw_text(dc,tab.left+12,tab.top+9,tabs[i],C_TEXT,g_heading);}
        else draw_text(dc,tab.left+12,tab.top+9,tabs[i],RGB(214,220,222),g_font);
    }
    {
        HPEN pen=CreatePen(PS_SOLID,1,C_LINE);HGDIOBJ op=SelectObject(dc,pen),ob=SelectObject(dc,GetStockObject(NULL_BRUSH));
        Rectangle(dc,center.left,center.top,center.right,center.bottom);
        SelectObject(dc,ob);SelectObject(dc,op);DeleteObject(pen);
    }
    if(g_page==PAGE_GRAPH)draw_graph(dc,center);
    else if(g_page==PAGE_CLAIMS)draw_claims(dc,center);
    else if(g_page==PAGE_SOURCES)draw_sources(dc,center);
    else draw_validation(dc,center);
    draw_text(dc,18,h-36,L"Registry dependency references only  ·  no theorem/proof verdicts",RGB(213,220,222),g_font);
    {
        wchar_t summary[220];
        (void)swprintf(summary,sizeof(summary)/sizeof(summary[0]),L"%lu CLAIMS     %lu REFERENCES     THEORY %hs",
            (unsigned long)g_graph.node_count,(unsigned long)g_graph.edge_count,g_graph.theory_version);
        draw_text(dc,w-490,h-36,summary,RGB(213,220,222),g_font);
    }
    (void)window;
}

static LRESULT CALLBACK graph_proc(HWND window,UINT message,WPARAM wp,LPARAM lp)
{
    switch(message){
    case WM_CREATE:
        g_window=window;
        g_filter=CreateWindowExW(WS_EX_CLIENTEDGE,L"EDIT",L"",WS_CHILD|WS_VISIBLE|WS_TABSTOP|ES_AUTOHSCROLL,0,0,10,10,window,(HMENU)(INT_PTR)ID_FILTER,GetModuleHandleW(NULL),NULL);
        g_list=CreateWindowExW(WS_EX_CLIENTEDGE,L"LISTBOX",L"",WS_CHILD|WS_VISIBLE|WS_TABSTOP|WS_VSCROLL|LBS_NOTIFY|LBS_NOINTEGRALHEIGHT,0,0,10,10,window,(HMENU)(INT_PTR)ID_LIST,GetModuleHandleW(NULL),NULL);
        g_inspector=CreateWindowExW(WS_EX_CLIENTEDGE,L"EDIT",L"",WS_CHILD|WS_VISIBLE|WS_VSCROLL|ES_MULTILINE|ES_AUTOVSCROLL|ES_READONLY,0,0,10,10,window,(HMENU)(INT_PTR)ID_INSPECTOR,GetModuleHandleW(NULL),NULL);
        g_status=CreateWindowExW(0,L"STATIC",L"Canonical claim graph loaded",WS_CHILD|WS_VISIBLE|SS_LEFT|SS_CENTERIMAGE,0,0,10,10,window,(HMENU)(INT_PTR)ID_STATUS,GetModuleHandleW(NULL),NULL);
        if(g_filter==NULL||g_list==NULL||g_inspector==NULL||g_status==NULL)return -1;
        SendMessageW(g_filter,EM_SETLIMITTEXT,160,0);SendMessageW(g_inspector,EM_SETLIMITTEXT,8192,0);
        SendMessageW(g_filter,WM_SETFONT,(WPARAM)g_font,TRUE);SendMessageW(g_list,WM_SETFONT,(WPARAM)g_font,TRUE);
        SendMessageW(g_inspector,WM_SETFONT,(WPARAM)g_font,TRUE);SendMessageW(g_status,WM_SETFONT,(WPARAM)g_font,TRUE);
        populate_list();if(g_selected<0)g_selected=kg_claim_graph_find_node(&g_graph,"K3-THM-001");if(g_selected<0)g_selected=0;
        populate_list();update_inspector();layout_children(window);return 0;
    case WM_SIZE:layout_children(window);InvalidateRect(window,NULL,FALSE);return 0;
    case WM_GETMINMAXINFO:{MINMAXINFO *m=(MINMAXINFO*)lp;m->ptMinTrackSize.x=1100;m->ptMinTrackSize.y=720;return 0;}
    case WM_COMMAND:
        if(LOWORD(wp)==ID_LIST&&HIWORD(wp)==LBN_SELCHANGE&&!g_loading){
            LRESULT row=SendMessageW(g_list,LB_GETCURSEL,0,0);
            if(row!=LB_ERR){LRESULT ix=SendMessageW(g_list,LB_GETITEMDATA,(WPARAM)row,0);select_node((int)ix);}
            return 0;
        }
        if(LOWORD(wp)==ID_FILTER&&HIWORD(wp)==EN_CHANGE&&!g_loading){populate_list();return 0;}
        break;
    case WM_LBUTTONDOWN:{
        int x=GET_X_LPARAM(lp),y=GET_Y_LPARAM(lp),i;
        if(y>=73&&y<=108&&x>=260&&x<260+4*106){g_page=(x-260)/106;InvalidateRect(window,NULL,FALSE);return 0;}
        if(g_page==PAGE_GRAPH)for(i=0;i<(int)g_card_count;++i){
            RECT r=g_cards[i].bounds;
            if(x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom){select_node(g_cards[i].node_index);return 0;}
        }
        break;
    }
    case WM_CTLCOLORSTATIC:{HDC dc=(HDC)wp;SetTextColor(dc,RGB(230,235,238));SetBkColor(dc,C_HEADER);return (LRESULT)g_header_brush;}
    case WM_CTLCOLOREDIT:
    case WM_CTLCOLORLISTBOX:{HDC dc=(HDC)wp;SetTextColor(dc,C_TEXT);SetBkColor(dc,RGB(255,255,255));return (LRESULT)g_input_brush;}
    case WM_PAINT:{PAINTSTRUCT ps;HDC dc=BeginPaint(window,&ps);g_card_count=0u;draw_window(window,dc);EndPaint(window,&ps);return 0;}
    case WM_CLOSE:ShowWindow(window,SW_HIDE);return 0;
    case WM_DESTROY:
        g_window=NULL;g_filter=NULL;g_list=NULL;g_inspector=NULL;g_status=NULL;
        if(g_font!=NULL)DeleteObject(g_font);if(g_heading!=NULL)DeleteObject(g_heading);if(g_mono!=NULL)DeleteObject(g_mono);
        if(g_header_brush!=NULL)DeleteObject(g_header_brush);if(g_sidebar_brush!=NULL)DeleteObject(g_sidebar_brush);
        if(g_canvas_brush!=NULL)DeleteObject(g_canvas_brush);if(g_panel_brush!=NULL)DeleteObject(g_panel_brush);
        if(g_input_brush!=NULL)DeleteObject(g_input_brush);
        g_font=NULL;g_heading=NULL;g_mono=NULL;g_header_brush=NULL;g_sidebar_brush=NULL;g_canvas_brush=NULL;g_panel_brush=NULL;g_input_brush=NULL;
        return 0;
    default:break;
    }
    return DefWindowProcW(window,message,wp,lp);
}

static int register_class(HINSTANCE instance)
{
    WNDCLASSW wc;ZeroMemory(&wc,sizeof(wc));wc.lpfnWndProc=graph_proc;wc.hInstance=instance;
    wc.hCursor=LoadCursorW(NULL,IDC_ARROW);wc.hbrBackground=g_canvas_brush;wc.lpszClassName=KG_VIEW_CLASS;
    if(RegisterClassW(&wc)!=0)return 1;
    return GetLastError()==ERROR_CLASS_ALREADY_EXISTS;
}

BOOL kg_graph_view_open(HWND owner,const wchar_t *path)
{
    char *json=NULL,error[256]={0};size_t bytes=0u;kg_result parsed;
    HINSTANCE instance=GetModuleHandleW(NULL);
    if(path==NULL||path[0]==L'\0')return FALSE;
    if(g_window!=NULL&&IsWindow(g_window)){ShowWindow(g_window,SW_SHOW);SetForegroundWindow(g_window);return TRUE;}
    if(!read_graph_file(path,&json,&bytes)){
        MessageBoxW(owner,L"Could not read the claim graph. Check its local path and the 1 MiB input limit.",L"Kaskad graph",MB_ICONWARNING|MB_OK);return FALSE;
    }
    parsed=kg_claim_graph_parse(json,bytes,&g_graph,error,sizeof(error));free(json);
    if(parsed!=KG_OK){
        wchar_t text[512];(void)swprintf(text,sizeof(text)/sizeof(text[0]),L"Claim graph rejected: %hs\r\n%hs",kg_result_name(parsed),error);
        MessageBoxW(owner,text,L"Kaskad graph input",MB_ICONERROR|MB_OK);return FALSE;
    }
    g_selected=kg_claim_graph_find_node(&g_graph,"K3-THM-001");g_page=PAGE_GRAPH;
    g_font=CreateFontW(-15,0,0,0,FW_NORMAL,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH|FF_DONTCARE,L"Segoe UI");
    g_heading=CreateFontW(-14,0,0,0,FW_SEMIBOLD,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH|FF_DONTCARE,L"Segoe UI");
    g_mono=CreateFontW(-14,0,0,0,FW_NORMAL,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,FIXED_PITCH|FF_MODERN,L"Consolas");
    g_header_brush=CreateSolidBrush(C_HEADER);g_sidebar_brush=CreateSolidBrush(C_SIDEBAR);
    g_canvas_brush=CreateSolidBrush(C_CANVAS);g_panel_brush=CreateSolidBrush(C_PANEL);g_input_brush=CreateSolidBrush(RGB(255,255,255));
    if(g_font==NULL||g_heading==NULL||g_mono==NULL||g_header_brush==NULL||g_sidebar_brush==NULL||
       g_canvas_brush==NULL||g_panel_brush==NULL||g_input_brush==NULL||!register_class(instance)){
        MessageBoxW(owner,L"Could not initialize the native graph workspace.",L"Kaskad",MB_ICONERROR|MB_OK);return FALSE;
    }
    g_window=CreateWindowExW(0,KG_VIEW_CLASS,L"Kaskad | Claim Dependency Graph",
        WS_OVERLAPPEDWINDOW|WS_CLIPCHILDREN,CW_USEDEFAULT,CW_USEDEFAULT,1640,1040,owner,NULL,instance,NULL);
    if(g_window==NULL)return FALSE;
    ShowWindow(g_window,SW_SHOW);UpdateWindow(g_window);return TRUE;
}
