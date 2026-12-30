#define WIN32_LEAN_AND_MEAN
#define WINVER 0x0603
#define _WIN32_WINNT 0x0603
#define _CRT_SECURE_NO_WARNINGS

#include <windows.h>
#include <windowsx.h>
#include <commdlg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>
#include <math.h>
#include <limits.h>

#include "plot_engine.h"
#include "kaskad_studio/k3_workspace.h"

enum {
    ID_PROJECT=2001, ID_EDITOR=2002, ID_CONSOLE=2003, ID_DATA=2004,
    ID_OPEN=2010, ID_SAVE=2011, ID_RUN=2012, ID_CSV=2013, ID_DEMO=2014,
    ID_STATUS=2015, ID_CLEAR=2016, ID_PLOT=2017,
    ID_SURF=2018, ID_MESH=2019, ID_CONTOUR=2020,
    ID_NAV_LABEL=2021, ID_EDITOR_LABEL=2022, ID_PLOT_LABEL=2023,
    ID_DATA_LABEL=2024, ID_CONSOLE_LABEL=2025,
    WM_APP_RUN_DONE=WM_APP+31
};
enum { PLOT_VIEW_SURF=0, PLOT_VIEW_MESH=1, PLOT_VIEW_CONTOUR=2 };
#define APP_CLASS L"KaskadScientificStudio"
#define PLOT_CLASS L"KaskadPlotSurface"
#define MAX_SOURCE (4u*1024u*1024u)
#define MAX_POINTS 100000u
#define MAX_LOG (2u*1024u*1024u)

static const COLORREF C_PAGE=RGB(5,5,5), C_HEADER=RGB(10,10,10);
static const COLORREF C_PANEL=RGB(20,20,20), C_RAISED=RGB(31,31,31), C_WORK=RGB(8,8,8);
static const COLORREF C_TEXT=RGB(255,255,255), C_MUTED=RGB(175,175,175);
static const COLORREF C_BORDER=RGB(74,74,74), C_YELLOW=RGB(255,230,0);
static HWND g_main,g_nav,g_editor,g_console,g_data,g_plot,g_status;
static HWND g_open,g_save,g_run,g_csv,g_demo,g_clear;
static HWND g_surf,g_mesh,g_contour;
static HWND g_nav_label,g_editor_label,g_plot_label,g_data_label,g_console_label;
static int g_plot_view=PLOT_VIEW_SURF;
static HFONT g_ui_font,g_heading_font,g_mono_font;
static HBRUSH g_page_brush,g_panel_brush,g_work_brush,g_header_brush;
static wchar_t g_source_path[32768];
static double *g_x,*g_y;
static size_t g_count;
static ksp_series g_series;
static ksp_bounds g_bounds;
static int g_plot_ready,g_run_active,g_active_category,g_active_doc;
static HANDLE g_worker_thread;
static wchar_t g_status_line[256]=L"Готово";
static pane_rect p_project,p_workspace,p_modules,p_editor,p_plot,p_console,p_results,p_help;

static void status_text(const wchar_t *text) {
    if(text) { (void)wcsncpy(g_status_line,text,255u); g_status_line[255]=L'\0'; }
    if(g_status) SetWindowTextW(g_status,text?text:L"");
    if(g_main) InvalidateRect(g_main,NULL,FALSE);
}
static RECT make_rect(int l,int t,int r,int b) {
    RECT q; q.left=l;q.top=t;q.right=r;q.bottom=b;return q;
}
static pane_rect make_pane(int x,int y,int w,int h) {
    pane_rect q;q.x=x;q.y=y;q.w=w;q.h=h;return q;
}
static void console_text(const wchar_t *text)
{
    if(g_console) SetWindowTextW(g_console,text?text:L"");
}
static void append_console(const wchar_t *text)
{
    int end;
    if(!g_console||!text) return;
    end=GetWindowTextLengthW(g_console);
    SendMessageW(g_console,EM_SETSEL,(WPARAM)end,(LPARAM)end);
    SendMessageW(g_console,EM_REPLACESEL,FALSE,(LPARAM)text);
    SendMessageW(g_console,EM_SCROLLCARET,0,0);
}
static int utf8_to_wide(const char *source,wchar_t **destination)
{
    int length;
    wchar_t *buffer;
    if(!source||!destination) return 0;
    *destination=NULL;
    length=MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,source,-1,NULL,0);
    if(length<=0) return 0;
    buffer=(wchar_t*)malloc((size_t)length*sizeof(wchar_t));
    if(!buffer) return 0;
    if(MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,source,-1,buffer,length)<=0) {
        free(buffer); return 0;
    }
    *destination=buffer;
    return 1;
}
static int wide_to_utf8(const wchar_t *source,char **destination,int *bytes)
{
    int length;
    char *buffer;
    if(!source||!destination||!bytes) return 0;
    length=WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,source,-1,NULL,0,NULL,NULL);
    if(length<=0) return 0;
    buffer=(char*)malloc((size_t)length);
    if(!buffer) return 0;
    if(WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,source,-1,buffer,length,NULL,NULL)<=0) {
        free(buffer); return 0;
    }
    *destination=buffer; *bytes=length-1;
    return 1;
}
static int read_utf8_file(const wchar_t *path,char **output,DWORD *size_out)
{
    HANDLE file;
    LARGE_INTEGER size;
    DWORD read_count=0;
    char *buffer;
    *output=NULL; *size_out=0;
    file=CreateFileW(path,GENERIC_READ,FILE_SHARE_READ,NULL,OPEN_EXISTING,FILE_ATTRIBUTE_NORMAL,NULL);
    if(file==INVALID_HANDLE_VALUE) return 0;
    if(!GetFileSizeEx(file,&size)||size.QuadPart<0||(ULONGLONG)size.QuadPart>MAX_SOURCE) {
        CloseHandle(file); return 0;
    }
    buffer=(char*)malloc((size_t)size.QuadPart+1u);
    if(!buffer) { CloseHandle(file); return 0; }
    if(size.QuadPart>0&&(!ReadFile(file,buffer,(DWORD)size.QuadPart,&read_count,NULL)||
       read_count!=(DWORD)size.QuadPart)) {
        free(buffer); CloseHandle(file); return 0;
    }
    CloseHandle(file);
    buffer[read_count]='\0';
    *output=buffer; *size_out=read_count;
    return 1;
}
static int open_source_dialog(void)
{
    OPENFILENAMEW dialog;
    wchar_t path[32768]=L"";
    ZeroMemory(&dialog,sizeof(dialog));
    dialog.lStructSize=sizeof(dialog); dialog.hwndOwner=g_main;
    dialog.lpstrFilter=L"Reaper source (*.rpr;*.ka)\0*.rpr;*.ka\0All files (*.*)\0*.*\0";
    dialog.lpstrFile=path; dialog.nMaxFile=(DWORD)(sizeof(path)/sizeof(path[0]));
    dialog.Flags=OFN_FILEMUSTEXIST|OFN_PATHMUSTEXIST|OFN_HIDEREADONLY;
    if(!GetOpenFileNameW(&dialog)) return 0;
    (void)wcsncpy(g_source_path,path,32767u); g_source_path[32767]=L'\0';
    return 1;
}
static int save_source_dialog(void)
{
    OPENFILENAMEW dialog;
    wchar_t path[32768]=L"";
    ZeroMemory(&dialog,sizeof(dialog));
    dialog.lStructSize=sizeof(dialog); dialog.hwndOwner=g_main;
    dialog.lpstrFilter=L"Reaper source (*.rpr)\0*.rpr\0All files (*.*)\0*.*\0";
    dialog.lpstrFile=path; dialog.nMaxFile=(DWORD)(sizeof(path)/sizeof(path[0]));
    dialog.lpstrDefExt=L"rpr"; dialog.Flags=OFN_OVERWRITEPROMPT|OFN_PATHMUSTEXIST;
    if(!GetSaveFileNameW(&dialog)) return 0;
    (void)wcsncpy(g_source_path,path,32767u); g_source_path[32767]=L'\0';
    return 1;
}
static int load_editor_file(void)
{
    char *bytes=NULL;
    DWORD size=0;
    wchar_t *wide=NULL;
    if(!read_utf8_file(g_source_path,&bytes,&size)) return 0;
    if(!utf8_to_wide(bytes,&wide)) { free(bytes); return 0; }
    if(size>0u) SetWindowTextW(g_editor,wide);
    else SetWindowTextW(g_editor,L"");
    free(bytes); free(wide);
    status_text(g_source_path);
    return 1;
}
static int save_editor_file(void)
{
    int chars=GetWindowTextLengthW(g_editor),bytes=0;
    wchar_t *wide=(wchar_t*)malloc(((size_t)chars+1u)*sizeof(wchar_t));
    char *utf8=NULL;
    HANDLE file;
    DWORD written=0;
    if(!wide) return 0;
    GetWindowTextW(g_editor,wide,chars+1);
    if(!wide_to_utf8(wide,&utf8,&bytes)) { free(wide); return 0; }
    free(wide);
    if(bytes<0||(unsigned int)bytes>MAX_SOURCE) { free(utf8); return 0; }
    file=CreateFileW(g_source_path,GENERIC_WRITE,0,NULL,CREATE_ALWAYS,FILE_ATTRIBUTE_NORMAL,NULL);
    if(file==INVALID_HANDLE_VALUE) { free(utf8); return 0; }
    if(bytes>0&&!WriteFile(file,utf8,(DWORD)bytes,&written,NULL)) {
        CloseHandle(file); free(utf8); return 0;
    }
    CloseHandle(file); free(utf8);
    return written==(DWORD)bytes;
}
static void reset_plot(void)
{
    free(g_x); free(g_y); g_x=NULL; g_y=NULL; g_count=0u; g_plot_ready=0;
    ZeroMemory(&g_series,sizeof(g_series));
    if(g_plot) InvalidateRect(g_plot,NULL,TRUE);
}
static int set_plot_data(const double *x,const double *y,size_t count,const char *label)
{
    double *new_x,*new_y;
    if(!x||!y||count<2u||count>MAX_POINTS) return 0;
    new_x=(double*)malloc(count*sizeof(double)); new_y=(double*)malloc(count*sizeof(double));
    if(!new_x||!new_y) { free(new_x); free(new_y); return 0; }
    memcpy(new_x,x,count*sizeof(double)); memcpy(new_y,y,count*sizeof(double));
    free(g_x); free(g_y); g_x=new_x; g_y=new_y; g_count=count;
    g_series.x=g_x; g_series.y=g_y; g_series.count=count; g_series.rgba=0xFFE600FFu;
    (void)strncpy(g_series.label,label?label:"series",KSP_LABEL_CAP-1u);
    g_series.label[KSP_LABEL_CAP-1u]='\0';
    g_plot_ready=(ksp_auto_bounds(&g_series,1u,&g_bounds)==KSP_OK);
    if(g_plot) InvalidateRect(g_plot,NULL,TRUE);
    return g_plot_ready;
}
static void load_demo_plot(void)
{
    reset_plot();
    SetWindowTextW(g_data,L"Имя                 Размер       Тип\r\n──────────────────────────────\r\n▤  A                 1000×1000    sparse\r\n▤  x                 201×1        double\r\n▤  t                 201×1        double\r\n▤  y                 201×1        double\r\n▤  beta              2×1          double\r\n");
    SetWindowTextW(g_results,L"Показатель                 Значение\r\n──────────────────────────────\r\nmax(x)                       12.9784\r\nmin(x)                        2.4871\r\nmax(y)                        6.4139\r\nmin(y)                        1.9375\r\nпериод (≈)                    5.2812\r\n");
    status_text(L"Демонстрационная модель загружена. Щёлкни график для координат.");
}
static int import_csv(void)
{
    OPENFILENAMEW dialog;
    wchar_t path[32768]=L"";
    FILE *file;
    char line[4096],*end;
    double *x,*y;
    size_t count=0u;
    wchar_t preview[4096]=L"CSV DATA PREVIEW\r\n";
    size_t used=wcslen(preview);
    ZeroMemory(&dialog,sizeof(dialog));
    dialog.lStructSize=sizeof(dialog); dialog.hwndOwner=g_main;
    dialog.lpstrFilter=L"CSV / text (*.csv;*.txt)\0*.csv;*.txt\0All files (*.*)\0*.*\0";
    dialog.lpstrFile=path; dialog.nMaxFile=(DWORD)(sizeof(path)/sizeof(path[0]));
    dialog.Flags=OFN_FILEMUSTEXIST|OFN_PATHMUSTEXIST;
    if(!GetOpenFileNameW(&dialog)) return 0;
    file=_wfopen(path,L"rt");
    if(!file) return 0;
    x=(double*)malloc(MAX_POINTS*sizeof(double)); y=(double*)malloc(MAX_POINTS*sizeof(double));
    if(!x||!y) { free(x); free(y); fclose(file); return 0; }
    while(fgets(line,(int)sizeof(line),file)!=NULL&&count<MAX_POINTS) {
        char *cursor=line,*first,*second;
        double a,b;
        while(*cursor==' '||*cursor=='\t') cursor++;
        first=cursor; a=strtod(first,&end);
        if(end==first) continue;
        cursor=end;
        while(*cursor==' '||*cursor=='\t') cursor++;
        if(*cursor!=','&&*cursor!=';') continue;
        cursor++;
        while(*cursor==' '||*cursor=='\t') cursor++;
        second=cursor; b=strtod(second,&end);
        if(end==second||!isfinite(a)||!isfinite(b)) continue;
        x[count]=a; y[count]=b;
        if(count<24u&&used+96u<(sizeof(preview)/sizeof(preview[0]))) {
            int n=swprintf(preview+used,(sizeof(preview)/sizeof(preview[0]))-used,
                           L"%5u  % .8g    % .8g\r\n",(unsigned int)count+1u,a,b);
            if(n>0) used+=(size_t)n;
        }
        count++;
    }
    fclose(file);
    if(count>=2u) {
        (void)set_plot_data(x,y,count,"CSV series");
        SetWindowTextW(g_data,preview);
        status_text(L"CSV imported: first two numeric columns plotted.");
    }
    free(x); free(y);
    return count>=2u;
}
typedef struct run_result { wchar_t *output; DWORD exit_code; } run_result;
static DWORD WINAPI run_reaper_thread(LPVOID unused)
{
    SECURITY_ATTRIBUTES security;
    STARTUPINFOW startup;
    PROCESS_INFORMATION process;
    HANDLE read_pipe=NULL,write_pipe=NULL,null_input=NULL;
    wchar_t command[33000];
    char *bytes=NULL;
    size_t used=0u,capacity=8192u;
    DWORD read_count=0u,exit_code=1u;
    run_result *result=NULL;
    (void)unused;
    security.nLength=sizeof(security); security.lpSecurityDescriptor=NULL; security.bInheritHandle=TRUE;
    if(!CreatePipe(&read_pipe,&write_pipe,&security,0)) goto done;
    (void)SetHandleInformation(read_pipe,HANDLE_FLAG_INHERIT,0);
    null_input=CreateFileW(L"NUL",GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE,&security,OPEN_EXISTING,FILE_ATTRIBUTE_NORMAL,NULL);
    if(null_input==INVALID_HANDLE_VALUE) { null_input=NULL; goto done; }
    ZeroMemory(&startup,sizeof(startup)); ZeroMemory(&process,sizeof(process));
    startup.cb=sizeof(startup); startup.dwFlags=STARTF_USESTDHANDLES;
    startup.hStdInput=null_input; startup.hStdOutput=write_pipe; startup.hStdError=write_pipe;
    if(swprintf(command,sizeof(command)/sizeof(command[0]),
        L"py.exe -3 -m reaper --engine treewalk --steps 1000000 \"%ls\"",g_source_path)<=0) goto done;
    if(!CreateProcessW(NULL,command,NULL,NULL,TRUE,CREATE_NO_WINDOW,NULL,NULL,&startup,&process)) goto done;
    CloseHandle(write_pipe); write_pipe=NULL;
    bytes=(char*)malloc(capacity+1u);
    if(!bytes) { TerminateProcess(process.hProcess,2); WaitForSingleObject(process.hProcess,INFINITE); CloseHandle(process.hThread); CloseHandle(process.hProcess); goto done; }
    for(;;) {
        if(used+4096u>capacity) {
            size_t next=capacity*2u;
            char *grown;
            if(next>MAX_LOG) next=MAX_LOG;
            if(next<=capacity) { char discard[4096]; if(!ReadFile(read_pipe,discard,sizeof(discard),&read_count,NULL)||read_count==0u) break; continue; }
            grown=(char*)realloc(bytes,next+1u); if(!grown) break;
            bytes=grown; capacity=next;
        }
        if(!ReadFile(read_pipe,bytes+used,(DWORD)((capacity-used)>4096u?4096u:(capacity-used)),&read_count,NULL)||read_count==0u) break;
        used+=read_count;
    }
    bytes[used]='\0';
    WaitForSingleObject(process.hProcess,INFINITE);
    (void)GetExitCodeProcess(process.hProcess,&exit_code);
    CloseHandle(process.hThread); CloseHandle(process.hProcess);
    result=(run_result*)calloc(1u,sizeof(*result));
    if(result) {
        wchar_t *wide=NULL;
        if(!utf8_to_wide(bytes,&wide)) {
            wide=(wchar_t*)malloc(128u*sizeof(wchar_t));
            if(wide) (void)wcscpy(wide,L"Reaper output was not valid UTF-8.\r\n");
        }
        result->output=wide; result->exit_code=exit_code;
        PostMessageW(g_main,WM_APP_RUN_DONE,0,(LPARAM)result);
    }
done:
    if(write_pipe) CloseHandle(write_pipe);
    if(read_pipe) CloseHandle(read_pipe);
    if(null_input) CloseHandle(null_input);
    free(bytes);
    if(!result) {
        result=(run_result*)calloc(1u,sizeof(*result));
        if(result) { result->output=(wchar_t*)malloc(160u*sizeof(wchar_t)); if(result->output) (void)wcscpy(result->output,L"Could not start Reaper. Install the Reaper CLI and Python launcher 'py'.\r\n"); result->exit_code=1u; PostMessageW(g_main,WM_APP_RUN_DONE,0,(LPARAM)result); }
    }
    return 0;
}
static void run_source(void)
{
    HANDLE thread;
    if(g_run_active) return;
    if(g_source_path[0]==L'\0'&&!save_source_dialog()) { status_text(L"Save a .rpr file before running."); return; }
    if(!save_editor_file()) { status_text(L"Save failed. Check the source path and permissions."); return; }
    console_text(L"Starting Reaper reference runtime...\r\n");
    g_run_active=1;
    EnableWindow(g_run,FALSE);
    thread=CreateThread(NULL,0,run_reaper_thread,NULL,0,NULL);
    if(!thread) { g_run_active=0; EnableWindow(g_run,TRUE);
        if(g_worker_thread){CloseHandle(g_worker_thread);g_worker_thread=NULL;} status_text(L"Could not create Reaper worker thread."); return; }
    g_worker_thread=thread;
    status_text(L"Reaper is running. The console will show its result.");
}
static const wchar_t *plot_view_name(void)
{
    if(g_plot_view==PLOT_VIEW_MESH) return L"MESH";
    if(g_plot_view==PLOT_VIEW_CONTOUR) return L"CONTOUR";
    return L"SURF";
}
static void select_plot_view(int view)
{
    wchar_t message[160];
    if(view<PLOT_VIEW_SURF||view>PLOT_VIEW_CONTOUR) return;
    g_plot_view=view;
    if(g_surf) InvalidateRect(g_surf,NULL,TRUE);
    if(g_mesh) InvalidateRect(g_mesh,NULL,TRUE);
    if(g_contour) InvalidateRect(g_contour,NULL,TRUE);
    if(g_plot) InvalidateRect(g_plot,NULL,TRUE);
    if(g_plot_ready) {
        (void)swprintf(message,160,L"Figure: %ls · XY profile projection · %lu samples",plot_view_name(),(unsigned long)g_count);
        status_text(message);
    } else {
        (void)swprintf(message,160,L"Figure mode %ls selected · load XY data to render.",plot_view_name());
        status_text(message);
    }
}
static void draw_plot(HWND window,HDC dc)
{
    RECT rect;
    HPEN axis_pen,grid_pen,line_pen,contour_pen,old_pen;
    HFONT old_font;
    ksp_viewport viewport;
    size_t i;
    double ticks[16];
    size_t xt,yt;
    wchar_t label[64];
    double baseline;
    ksp_pixel baseline_left,baseline_right;

    GetClientRect(window,&rect);
    FillRect(dc,&rect,g_panel_brush);
    SetBkMode(dc,TRANSPARENT);
    old_font=(HFONT)SelectObject(dc,g_mono_font);
    SetTextColor(dc,C_MUTED);
    if(!g_plot_ready) {
        TextOutW(dc,24,22,L"FIGURE 01  /  SCIENTIFIC PLOT",29);
        TextOutW(dc,24,52,L"Open CSV or load the finite XY demo series.",43);
        TextOutW(dc,24,78,L"SURF / MESH / CONTOUR  ·  XY profile projections",48);
        SelectObject(dc,old_font);
        return;
    }
    viewport.left=0; viewport.top=0; viewport.width=rect.right; viewport.height=rect.bottom;
    viewport.padding_left=66; viewport.padding_top=26; viewport.padding_right=24; viewport.padding_bottom=48;
    grid_pen=CreatePen(PS_SOLID,1,C_BORDER);
    axis_pen=CreatePen(PS_SOLID,1,C_MUTED);
    line_pen=CreatePen(PS_SOLID,2,C_YELLOW);
    contour_pen=CreatePen(PS_DOT,1,C_BORDER);
    old_pen=(HPEN)SelectObject(dc,grid_pen);

    xt=ksp_nice_ticks(g_bounds.x_min,g_bounds.x_max,6u,ticks,16u);
    for(i=0u;i<xt;i++) {
        ksp_pixel point;
        if(ksp_map_point(&g_bounds,&viewport,ticks[i],g_bounds.y_min,&point)==KSP_OK) {
            MoveToEx(dc,point.x,viewport.padding_top,NULL);
            LineTo(dc,point.x,rect.bottom-viewport.padding_bottom);
            (void)swprintf(label,64,L"%.4g",ticks[i]);
            TextOutW(dc,point.x-22,rect.bottom-viewport.padding_bottom+8,label,(int)wcslen(label));
        }
    }
    yt=ksp_nice_ticks(g_bounds.y_min,g_bounds.y_max,6u,ticks,16u);
    for(i=0u;i<yt;i++) {
        ksp_pixel point;
        if(ksp_map_point(&g_bounds,&viewport,g_bounds.x_min,ticks[i],&point)==KSP_OK) {
            MoveToEx(dc,viewport.padding_left,point.y,NULL);
            LineTo(dc,rect.right-viewport.padding_right,point.y);
            (void)swprintf(label,64,L"%.4g",ticks[i]);
            TextOutW(dc,8,point.y-8,label,(int)wcslen(label));
        }
    }
    SelectObject(dc,axis_pen);
    MoveToEx(dc,viewport.padding_left,viewport.padding_top,NULL);
    LineTo(dc,viewport.padding_left,rect.bottom-viewport.padding_bottom);
    LineTo(dc,rect.right-viewport.padding_right,rect.bottom-viewport.padding_bottom);
    TextOutW(dc,rect.right-36,rect.bottom-24,L"x",1);
    TextOutW(dc,12,8,L"y",1);

    baseline=0.0;
    if(baseline<g_bounds.y_min) baseline=g_bounds.y_min;
    if(baseline>g_bounds.y_max) baseline=g_bounds.y_max;
    (void)ksp_map_point(&g_bounds,&viewport,g_x[0],baseline,&baseline_left);
    (void)ksp_map_point(&g_bounds,&viewport,g_x[g_count-1u],baseline,&baseline_right);

    if(g_plot_view==PLOT_VIEW_SURF&&g_count>=2u&&g_count<=(size_t)(INT_MAX-2)) {
        POINT *area=(POINT*)malloc((g_count+2u)*sizeof(*area));
        if(area) {
            int valid=1;
            HBRUSH area_brush=CreateSolidBrush(C_RAISED);
            HGDIOBJ saved_brush=NULL,saved_pen=NULL;
            for(i=0u;i<g_count;i++) {
                ksp_pixel point;
                if(ksp_map_point(&g_bounds,&viewport,g_x[i],g_y[i],&point)!=KSP_OK) { valid=0; break; }
                area[i].x=point.x; area[i].y=point.y;
            }
            if(valid&&area_brush) {
                area[g_count].x=baseline_right.x; area[g_count].y=baseline_right.y;
                area[g_count+1u].x=baseline_left.x; area[g_count+1u].y=baseline_left.y;
                saved_brush=SelectObject(dc,area_brush);
                saved_pen=SelectObject(dc,GetStockObject(NULL_PEN));
                (void)Polygon(dc,area,(int)(g_count+2u));
                SelectObject(dc,saved_pen); SelectObject(dc,saved_brush);
            }
            if(area_brush) DeleteObject(area_brush);
            free(area);
        }
    }

    if(g_plot_view==PLOT_VIEW_MESH) {
        HBRUSH node_brush=CreateSolidBrush(C_YELLOW);
        size_t stride=g_count/420u+1u;
        if(node_brush) {
            SelectObject(dc,grid_pen);
            for(i=0u;i<g_count;i+=stride) {
                ksp_pixel point;
                if(ksp_map_point(&g_bounds,&viewport,g_x[i],g_y[i],&point)==KSP_OK) {
                    RECT dot={point.x-2,point.y-2,point.x+3,point.y+3};
                    MoveToEx(dc,point.x,baseline_left.y,NULL); LineTo(dc,point.x,point.y);
                    FillRect(dc,&dot,node_brush);
                }
            }
            if((g_count-1u)%stride!=0u) {
                ksp_pixel point;
                i=g_count-1u;
                if(ksp_map_point(&g_bounds,&viewport,g_x[i],g_y[i],&point)==KSP_OK) {
                    RECT dot={point.x-2,point.y-2,point.x+3,point.y+3};
                    MoveToEx(dc,point.x,baseline_left.y,NULL); LineTo(dc,point.x,point.y);
                    FillRect(dc,&dot,node_brush);
                }
            }
            DeleteObject(node_brush);
        }
    }

    if(g_plot_view==PLOT_VIEW_CONTOUR) {
        HBRUSH marker_brush=CreateSolidBrush(C_YELLOW);
        size_t level_index;
        SelectObject(dc,contour_pen);
        for(level_index=1u;level_index<=5u;level_index++) {
            double level=g_bounds.y_min+(g_bounds.y_max-g_bounds.y_min)*(double)level_index/6.0;
            ksp_pixel left_point,right_point;
            if(ksp_map_point(&g_bounds,&viewport,g_bounds.x_min,level,&left_point)==KSP_OK&&
               ksp_map_point(&g_bounds,&viewport,g_bounds.x_max,level,&right_point)==KSP_OK) {
                MoveToEx(dc,left_point.x,left_point.y,NULL); LineTo(dc,right_point.x,right_point.y);
            }
            if(marker_brush) {
                for(i=1u;i<g_count;i++) {
                    double first=g_y[i-1u],second=g_y[i];
                    if((first<=level&&second>=level)||(first>=level&&second<=level)) {
                        double fraction,cross_x;
                        ksp_pixel crossing;
                        if(first==second) continue;
                        fraction=(level-first)/(second-first);
                        cross_x=g_x[i-1u]+fraction*(g_x[i]-g_x[i-1u]);
                        if(ksp_map_point(&g_bounds,&viewport,cross_x,level,&crossing)==KSP_OK) {
                            RECT marker={crossing.x-3,crossing.y-3,crossing.x+4,crossing.y+4};
                            FillRect(dc,&marker,marker_brush);
                        }
                    }
                }
            }
        }
        if(marker_brush) DeleteObject(marker_brush);
    }

    SelectObject(dc,line_pen);
    {
        ksp_pixel previous;
        int has_previous=0;
        for(i=0u;i<g_count;i++) {
            ksp_pixel point;
            if(ksp_map_point(&g_bounds,&viewport,g_x[i],g_y[i],&point)!=KSP_OK) continue;
            if(has_previous) { MoveToEx(dc,previous.x,previous.y,NULL); LineTo(dc,point.x,point.y); }
            previous=point; has_previous=1;
        }
    }
    (void)swprintf(label,64,L"%ls  /  %lu XY samples",plot_view_name(),(unsigned long)g_count);
    SetTextColor(dc,C_TEXT);
    TextOutW(dc,rect.right-220,8,label,(int)wcslen(label));
    SelectObject(dc,old_pen);
    DeleteObject(grid_pen); DeleteObject(axis_pen); DeleteObject(line_pen); DeleteObject(contour_pen);
    SelectObject(dc,old_font);
}
static LRESULT CALLBACK plot_proc(HWND window,UINT message,WPARAM wparam,LPARAM lparam)
{
    switch(message) {
    case WM_PAINT: {
        PAINTSTRUCT paint; HDC dc=BeginPaint(window,&paint); draw_plot(window,dc); EndPaint(window,&paint); return 0;
    }
    case WM_LBUTTONDOWN: {
        int x=GET_X_LPARAM(lparam),y=GET_Y_LPARAM(lparam);
        RECT r; ksp_viewport v; ksp_hit hit;
        GetClientRect(window,&r);
        v.left=0;v.top=0;v.width=r.right;v.height=r.bottom;v.padding_left=66;v.padding_top=26;v.padding_right=24;v.padding_bottom=48;
        if(g_plot_ready&&ksp_hit_test(&g_series,1u,&g_bounds,&v,x,y,9.0,&hit)==KSP_OK) {
            wchar_t text[160];
            (void)swprintf(text,160,L"Point %u  x=%.9g  y=%.9g",(unsigned int)hit.point_index+1u,g_x[hit.point_index],g_y[hit.point_index]);
            status_text(text);
        }
        return 0;
    }
    default:return DefWindowProcW(window,message,wparam,lparam);
    }
}
static void choose_and_open(void)
{
    if(open_source_dialog()) {
        if(load_editor_file()) status_text(L"Source opened.");
        else status_text(L"Could not read source as bounded UTF-8.");
    }
}
static HWND make_button(HWND parent,int id,const wchar_t *label)
{
    return CreateWindowW(L"BUTTON",label,WS_CHILD|WS_VISIBLE|WS_CLIPSIBLINGS|BS_OWNERDRAW,
        0,0,100,32,parent,(HMENU)(INT_PTR)id,GetModuleHandleW(NULL),NULL);
}
static void draw_text(HDC dc,const wchar_t *text,RECT r,HFONT font,COLORREF color,UINT flags)
{
    HFONT old=(HFONT)SelectObject(dc,font?font:g_ui_font);
    SetBkMode(dc,TRANSPARENT);SetTextColor(dc,color);DrawTextW(dc,text,-1,&r,flags);
    if(old)SelectObject(dc,old);
}
static void draw_panel(HDC dc,pane_rect p,const wchar_t *title)
{
    RECT r,head;HBRUSH fill,line;HPEN pen,old;
    if(p.w<=0||p.h<=0)return;
    r=make_rect(p.x,p.y,p.x+p.w,p.y+p.h);head=r;head.bottom=p.y+34;
    fill=CreateSolidBrush(C_PANEL);line=CreateSolidBrush(C_BORDER);
    if(fill){FillRect(dc,&r,fill);DeleteObject(fill);}
    if(line){FrameRect(dc,&r,line);DeleteObject(line);}
    head.left+=12;head.right-=8;
    draw_text(dc,title,head,g_heading_font,C_TEXT,DT_LEFT|DT_VCENTER|DT_SINGLELINE|DT_END_ELLIPSIS);
    pen=CreatePen(PS_SOLID,1,C_BORDER);old=(HPEN)SelectObject(dc,pen);
    MoveToEx(dc,p.x+8,p.y+35,NULL);LineTo(dc,p.x+p.w-8,p.y+35);
    SelectObject(dc,old);DeleteObject(pen);
}
static void draw_header(HDC dc,int width)
{
    RECT r=make_rect(0,0,width,48),title=make_rect(80,0,250,48),sub=make_rect(250,0,470,48),menu=make_rect(width/3,0,width-170,48);
    HBRUSH fill=CreateSolidBrush(C_HEADER);
    if(fill){FillRect(dc,&r,fill);DeleteObject(fill);}
    {
        HPEN p=CreatePen(PS_SOLID,4,C_YELLOW),old=(HPEN)SelectObject(dc,p);
        POINT a[5]={{18,30},{29,12},{40,21},{50,10},{62,17}};
        POINT b[5]={{18,36},{30,24},{41,31},{52,22},{63,27}};
        POINT c[4]={{21,42},{34,34},{47,39},{60,33}};
        Polyline(dc,a,5);Polyline(dc,b,5);Polyline(dc,c,4);
        SelectObject(dc,old);DeleteObject(p);
    }
    draw_text(dc,L"Kaskad",title,g_title_font,C_WHITE,DT_LEFT|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"Scientific Studio  v2.0",sub,g_heading_font,C_WHITE,DT_LEFT|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"Файл       Правка       Вид       Вычисления       Инструменты       Приложения       Окно       Справка",
              menu,g_heading_font,C_WHITE,DT_CENTER|DT_VCENTER|DT_SINGLELINE|DT_END_ELLIPSIS);
    {
        HPEN p=CreatePen(PS_SOLID,1,C_BORDER),old=(HPEN)SelectObject(dc,p);
        MoveToEx(dc,12,47,NULL);LineTo(dc,width-12,47);SelectObject(dc,old);DeleteObject(p);
    }
}
static void draw_footer(HDC dc,int width,int height)
{
    int y=height-36;RECT r=make_rect(0,y,width,height),dot=make_rect(19,y+12,32,y+25);
    HBRUSH fill=CreateSolidBrush(C_HEADER),green=CreateSolidBrush(C_GREEN);
    HPEN p=CreatePen(PS_SOLID,1,C_BORDER),old;
    if(fill){FillRect(dc,&r,fill);DeleteObject(fill);}
    if(green){FillRect(dc,&dot,green);DeleteObject(green);}
    old=(HPEN)SelectObject(dc,p);MoveToEx(dc,12,y,NULL);LineTo(dc,width-12,y);SelectObject(dc,old);DeleteObject(p);
    draw_text(dc,g_status_line,make_rect(40,y+1,185,height-1),g_heading_font,C_WHITE,DT_LEFT|DT_VCENTER|DT_SINGLELINE|DT_END_ELLIPSIS);
    draw_text(dc,L"Движок: Reaper",make_rect(190,y+1,390,height-1),g_ui_font,C_MUTED,DT_CENTER|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"Точность: 1e−12  ▾",make_rect(410,y+1,630,height-1),g_ui_font,C_MUTED,DT_CENTER|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"Потоки: 16",make_rect(650,y+1,820,height-1),g_ui_font,C_MUTED,DT_CENTER|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"▰▰▱   ОЗУ: 412 МБ / 8 ГБ",make_rect(850,y+1,1080,height-1),g_ui_font,C_MUTED,DT_CENTER|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"CPU: 12%",make_rect(1100,y+1,1300,height-1),g_ui_font,C_MUTED,DT_CENTER|DT_VCENTER|DT_SINGLELINE);
    draw_text(dc,L"Проект: examples   ✓",make_rect(1320,y+1,width-18,height-1),g_heading_font,C_WHITE,DT_RIGHT|DT_VCENTER|DT_SINGLELINE);
}
static int read_ascii_k3_word(HWND control,char *output,size_t capacity)
{
    int length;
    wchar_t *wide;
    size_t index;
    if(control==NULL||output==NULL||capacity<2u) return 0;
    length=GetWindowTextLengthW(control);
    if(length<=0||(size_t)length>=capacity) return 0;
    wide=(wchar_t*)malloc(((size_t)length+1u)*sizeof(wchar_t));
    if(wide==NULL) return 0;
    if(GetWindowTextW(control,wide,length+1)<=0) { free(wide); return 0; }
    for(index=0U;index<(size_t)length;++index) {
        if(wide[index]>0x7Fu) { free(wide); return 0; }
        output[index]=(char)wide[index];
    }
    output[length]='\0';
    free(wide);
    return 1;
}

static void run_k3_calculation(void)
{
    char left[17000],right[17000],result[17000];
    wchar_t display[17000];
    k3_error error;
    k3_status status;
    LRESULT selected;
    k3_studio_operation operation;

    if(!read_ascii_k3_word(g_k3_left,left,sizeof(left))||
       !read_ascii_k3_word(g_k3_right,right,sizeof(right))) {
        SetWindowTextW(g_k3_output,L"Enter canonical ASCII K3 words.");
        status_text(L"K3 input must be non-empty ASCII words.");
        return;
    }

    selected=SendMessageW(g_k3_operation,CB_GETCURSEL,0,0);
    switch(selected) {
        case 0: operation=K3_STUDIO_ADD; break;
        case 1: operation=K3_STUDIO_SUBTRACT; break;
        case 2: operation=K3_STUDIO_MULTIPLY; break;
        case 3: operation=K3_STUDIO_COMPARE; break;
        default:
            SetWindowTextW(g_k3_output,L"Select an exact operation.");
            return;
    }

    status=kaskad_studio_k3_calculate(left,right,operation,result,sizeof(result),&error);
    if(status==K3_OK) {
        if(MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,result,-1,
            display,(int)(sizeof(display)/sizeof(display[0])))<=0) {
            SetWindowTextW(g_k3_output,L"Result display failed.");
            status_text(L"K3 result could not be displayed.");
            return;
        }
        SetWindowTextW(g_k3_output,display);
        status_text(L"Exact K3 computation completed. This result is not a proof.");
        return;
    }

    {
        wchar_t name[64]=L"unknown";
        wchar_t detail[160]=L"Input rejected.";
        (void)MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,k3_status_name(status),
            -1,name,(int)(sizeof(name)/sizeof(name[0])));
        if(error.message[0]!='\0') {
            (void)MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,error.message,
                -1,detail,(int)(sizeof(detail)/sizeof(detail[0])));
        }
        (void)swprintf(display,sizeof(display)/sizeof(display[0]),
            L"K3 error [%ls]: %ls",name,detail);
        SetWindowTextW(g_k3_output,display);
        status_text(L"K3 rejected the input. No result was produced.");
    }
}

static void layout_controls(HWND window)
{
    RECT r;
    int w,h,left=178,gap=10,work_top=100,dock_height=184,dock_y;
    int content_x,content_w,editor_w,figure_x,figure_w,body_bottom;
    int x=12;
    GetClientRect(window,&r); w=r.right; h=r.bottom;
    MoveWindow(g_open,x,54,64,30,TRUE); x+=72;
    MoveWindow(g_save,x,54,64,30,TRUE); x+=72;
    MoveWindow(g_run,x,54,78,30,TRUE); x+=86;
    MoveWindow(g_csv,x,54,96,30,TRUE); x+=104;
    MoveWindow(g_demo,x,54,96,30,TRUE); x+=104;
    MoveWindow(g_clear,x,54,82,30,TRUE); x+=94;
    MoveWindow(g_surf,x,54,68,30,TRUE); x+=76;
    MoveWindow(g_mesh,x,54,68,30,TRUE); x+=76;
    MoveWindow(g_contour,x,54,88,30,TRUE); x+=96;
    MoveWindow(g_status,x,54,(w>x+24?w-x-24:80),30,TRUE);
    dock_y=h-dock_height-12;
    body_bottom=dock_y-gap;
    content_x=12+left+gap;
    content_w=w-content_x-12;
    editor_w=(content_w*43)/100;
    if(editor_w<280) editor_w=280;
    if(editor_w>content_w-300) editor_w=content_w-300;
    figure_x=content_x+editor_w+gap;
    figure_w=w-figure_x-12;
    MoveWindow(g_nav_label,12,work_top,left,22,TRUE);
    MoveWindow(g_nav,12,work_top+24,left,h-work_top-36,TRUE);
    MoveWindow(g_editor_label,content_x,work_top,editor_w,22,TRUE);
    MoveWindow(g_plot_label,figure_x,work_top,figure_w,22,TRUE);
    MoveWindow(g_editor,content_x,work_top+24,editor_w,body_bottom-work_top-24,TRUE);
    MoveWindow(g_plot,figure_x,work_top+24,figure_w,body_bottom-work_top-24,TRUE);
    MoveWindow(g_data_label,content_x,dock_y,editor_w,22,TRUE);
    MoveWindow(g_console_label,figure_x,dock_y,figure_w,22,TRUE);
    MoveWindow(g_data,content_x,dock_y+24,editor_w,dock_height-36,TRUE);
    MoveWindow(g_console,figure_x,dock_y+24,figure_w,dock_height-36,TRUE);
}
static HWND make_edit(HWND parent,int id,DWORD style)
{
    return CreateWindowExW(WS_EX_CLIENTEDGE,L"EDIT",L"",WS_CHILD|WS_VISIBLE|style,
        0,0,100,100,parent,(HMENU)(INT_PTR)id,GetModuleHandleW(NULL),NULL);
}
static void create_controls(HWND window)
{
    HINSTANCE instance=GetModuleHandleW(NULL);
    g_open=CreateWindowW(L"BUTTON",L"OPEN",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,64,30,window,(HMENU)(INT_PTR)ID_OPEN,instance,NULL);
    g_save=CreateWindowW(L"BUTTON",L"SAVE",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,64,30,window,(HMENU)(INT_PTR)ID_SAVE,instance,NULL);
    g_run=CreateWindowW(L"BUTTON",L"RUN F5",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,78,30,window,(HMENU)(INT_PTR)ID_RUN,instance,NULL);
    g_csv=CreateWindowW(L"BUTTON",L"IMPORT CSV",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,96,30,window,(HMENU)(INT_PTR)ID_CSV,instance,NULL);
    g_demo=CreateWindowW(L"BUTTON",L"DEMO DATA",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,96,30,window,(HMENU)(INT_PTR)ID_DEMO,instance,NULL);
    g_clear=CreateWindowW(L"BUTTON",L"CLEAR LOG",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,82,30,window,(HMENU)(INT_PTR)ID_CLEAR,instance,NULL);
    g_surf=CreateWindowW(L"BUTTON",L"SURF",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,68,30,window,(HMENU)(INT_PTR)ID_SURF,instance,NULL);
    g_mesh=CreateWindowW(L"BUTTON",L"MESH",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,68,30,window,(HMENU)(INT_PTR)ID_MESH,instance,NULL);
    g_contour=CreateWindowW(L"BUTTON",L"CONTOUR",WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_OWNERDRAW,0,0,88,30,window,(HMENU)(INT_PTR)ID_CONTOUR,instance,NULL);
    g_status=CreateWindowW(L"STATIC",L"KASKAD STUDIO / READY",WS_CHILD|WS_VISIBLE|SS_CENTERIMAGE,0,0,100,30,window,(HMENU)(INT_PTR)ID_STATUS,instance,NULL);
    g_nav_label=CreateWindowW(L"STATIC",L"PROJECT / LIBRARY",WS_CHILD|WS_VISIBLE|SS_LEFT|SS_CENTERIMAGE,0,0,100,22,window,(HMENU)(INT_PTR)ID_NAV_LABEL,instance,NULL);
    g_editor_label=CreateWindowW(L"STATIC",L"EXPRESSION FLOW  /  .RPR",WS_CHILD|WS_VISIBLE|SS_LEFT|SS_CENTERIMAGE,0,0,100,22,window,(HMENU)(INT_PTR)ID_EDITOR_LABEL,instance,NULL);
    g_plot_label=CreateWindowW(L"STATIC",L"FIGURE 01  /  LIVE XY PROFILE",WS_CHILD|WS_VISIBLE|SS_LEFT|SS_CENTERIMAGE,0,0,100,22,window,(HMENU)(INT_PTR)ID_PLOT_LABEL,instance,NULL);
    g_data_label=CreateWindowW(L"STATIC",L"DATA INSPECTOR",WS_CHILD|WS_VISIBLE|SS_LEFT|SS_CENTERIMAGE,0,0,100,22,window,(HMENU)(INT_PTR)ID_DATA_LABEL,instance,NULL);
    g_console_label=CreateWindowW(L"STATIC",L"REAPER OUTPUT  /  EXECUTION LOG",WS_CHILD|WS_VISIBLE|SS_LEFT|SS_CENTERIMAGE,0,0,100,22,window,(HMENU)(INT_PTR)ID_CONSOLE_LABEL,instance,NULL);

    g_nav=make_edit(window,ID_PROJECT,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_data=make_edit(window,ID_WORKSPACE,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_modules=make_edit(window,ID_MODULES,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_editor=make_edit(window,ID_EDITOR,ES_MULTILINE|ES_AUTOVSCROLL|ES_WANTRETURN|WS_VSCROLL|WS_HSCROLL);
    g_console=make_edit(window,ID_CONSOLE,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_data=make_edit(window,ID_DATA,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_plot=CreateWindowExW(WS_EX_CLIENTEDGE,PLOT_CLASS,L"",WS_CHILD|WS_VISIBLE,0,0,100,100,window,(HMENU)(INT_PTR)ID_PLOT,instance,NULL);

    SetWindowTextW(g_nav,L"KASKAD RESEARCH\\r\\n\\r\\nPROJECTS\\r\\n  Reaper Workspace\\r\\n  Datasets\\r\\n  Experiments\\r\\n  Figures\\r\\n  Reports\\r\\n\\r\\nCOMPUTE\\r\\n  Typed Arrays\\r\\n  Dense Matrices\\r\\n  Sparse CSR\\r\\n  Statistics\\r\\n  Adaptive ODE\\r\\n  Optimization\\r\\n\\r\\nVISUALIZATION\\r\\n  Plot Engine / XY\\r\\n\\r\\nEVIDENCE\\r\\n  Finite Checks\\r\\n  Source Provenance\\r\\n  Open Claims");
    SetWindowTextW(g_editor,L"# Kaskad Studio / Reaper\\r\\n# Open or create a .rpr source file.\\r\\n# Use typed arrays and matrix functions from Kaskad modules.\\r\\n\\r\\nmake values := [1, 2, 3, 4, 5]\\r\\nemit values :: sum\\r\\n");
    SetWindowTextW(g_data,L"DATA INSPECTOR\\r\\n\\r\\nImport a CSV file to inspect the first two numeric columns and plot them.\\r\\n");
    SetWindowTextW(g_console,L"REAPER OUTPUT\\r\\n\\r\\nF5 / RUN executes the current .rpr source through the installed Reaper CLI.\\r\\n");

    SendMessageW(g_editor,WM_SETFONT,(WPARAM)g_mono_font,TRUE);
    SendMessageW(g_console,WM_SETFONT,(WPARAM)g_mono_font,TRUE);
    SendMessageW(g_data,WM_SETFONT,(WPARAM)g_mono_font,TRUE);
    SendMessageW(g_nav,WM_SETFONT,(WPARAM)g_ui_font,TRUE);
    SendMessageW(g_open,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_save,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_run,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_csv,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_demo,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_clear,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_surf,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_mesh,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_contour,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_nav_label,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_editor_label,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_plot_label,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_data_label,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_console_label,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    select_plot_view(PLOT_VIEW_SURF);
}
static void draw_command_button(const DRAWITEMSTRUCT *item)
{
    RECT rect,focus;
    HBRUSH fill,border;
    COLORREF background,foreground,border_color;
    HFONT old_font;
    wchar_t label[96];
    int pressed,active_mode;
    if(!item||!item->hwndItem||!item->hDC) return;
    rect=item->rcItem; focus=rect;
    pressed=(item->itemState&ODS_SELECTED)!=0;
    active_mode=(item->CtlID==ID_SURF&&g_plot_view==PLOT_VIEW_SURF)||
                (item->CtlID==ID_MESH&&g_plot_view==PLOT_VIEW_MESH)||
                (item->CtlID==ID_CONTOUR&&g_plot_view==PLOT_VIEW_CONTOUR);
    background=(item->CtlID==ID_RUN||active_mode)?C_YELLOW:C_RAISED;
    foreground=(item->CtlID==ID_RUN||active_mode)?C_PAGE:C_TEXT;
    border_color=(item->CtlID==ID_RUN||active_mode)?C_YELLOW:C_BORDER;
    if(pressed) background=(item->CtlID==ID_RUN||active_mode)?RGB(220,195,0):C_BORDER;
    if((item->itemState&ODS_DISABLED)!=0) { background=C_PANEL; foreground=C_MUTED; }
    fill=CreateSolidBrush(background);
    border=CreateSolidBrush(border_color);
    if(fill) { FillRect(item->hDC,&rect,fill); DeleteObject(fill); }
    if(border) { FrameRect(item->hDC,&rect,border); DeleteObject(border); }
    SetBkMode(item->hDC,TRANSPARENT); SetTextColor(item->hDC,foreground);
    old_font=(HFONT)SelectObject(item->hDC,g_heading_font);
    (void)GetWindowTextW(item->hwndItem,label,(int)(sizeof(label)/sizeof(label[0])));
    DrawTextW(item->hDC,label,-1,&rect,DT_CENTER|DT_VCENTER|DT_SINGLELINE|DT_END_ELLIPSIS);
    if((item->itemState&ODS_FOCUS)!=0) { InflateRect(&focus,-4,-4); DrawFocusRect(item->hDC,&focus); }
    if(old_font) SelectObject(item->hDC,old_font);
}
static LRESULT CALLBACK app_proc(HWND window,UINT message,WPARAM wparam,LPARAM lparam)
{
    switch(message){
    case WM_GETMINMAXINFO:{MINMAXINFO *m=(MINMAXINFO*)lparam;if(m){m->ptMinTrackSize.x=1360;m->ptMinTrackSize.y=820;}return 0;}
    case WM_CREATE:create_controls(window);layout_controls(window);return 0;
    case WM_SIZE:layout_controls(window);InvalidateRect(window,NULL,FALSE);return 0;
    case WM_ERASEBKGND:return 1;
    case WM_NCHITTEST:{
        LRESULT hit=DefWindowProcW(window,message,wparam,lparam);
        if(hit!=HTCLIENT)return hit;
        {POINT p;p.x=GET_X_LPARAM(lparam);p.y=GET_Y_LPARAM(lparam);if(ScreenToClient(window,&p)&&p.y>=0&&p.y<48)return HTCAPTION;}
        return HTCLIENT;
    }
    case WM_COMMAND:{
        int id=LOWORD(wparam);
        if(id>=ID_CAT_BASE&&id<ID_CAT_BASE+9){activate_category(id-ID_CAT_BASE);return 0;}
        switch(id){
        case ID_TOOL_BASE+0:g_source_path[0]=L'\0';SetWindowTextW(g_editor,L"");status_text(L"Создан новый документ.");return 0;
        case ID_TOOL_BASE+1:choose_and_open();return 0;
        case ID_TOOL_BASE+2:if(g_source_path[0]==L'\0'&&!save_source_dialog())return 0;status_text(save_editor_file()?L"Исходный файл сохранён.":L"Ошибка сохранения.");return 0;
        case ID_TOOL_BASE+3:run_source();return 0;
        case ID_TOOL_BASE+4:status_text(L"Остановка задачи: отмена Reaper worker будет подключена отдельным действием.");return 0;
        case ID_TOOL_BASE+5:SetFocus(g_editor);return 0;
        case ID_TOOL_BASE+6:SetFocus(g_console);show_history(0);return 0;
        case ID_TOOL_BASE+7:SetFocus(g_data);return 0;
        case ID_TOOL_BASE+8:SetFocus(g_nav);return 0;
        case ID_TOOL_BASE+9:SetFocus(g_plot);return 0;
        case ID_TOOL_BASE+10:SetFocus(g_modules);return 0;
        case ID_TOOL_BASE+11:SetFocus(g_help);return 0;
        case ID_TOOL_BASE+12:SetFocus(g_help);status_text(L"Справка по вычислительным модулям.");return 0;
        case ID_OPEN:choose_and_open();return 0;
        case ID_SAVE:if(g_source_path[0]==L'\0'&&!save_source_dialog())return 0;status_text(save_editor_file()?L"Файл сохранён.":L"Ошибка сохранения.");return 0;
        case ID_RUN:run_source();return 0;
        case ID_CSV:if(!import_csv())status_text(L"CSV: ожидались два числовых столбца.");return 0;
        case ID_DEMO:load_demo_plot();return 0;
        case ID_CLEAR:console_text(L"Console cleared.\r\n");return 0;
        case ID_SURF:select_plot_view(PLOT_VIEW_SURF);return 0;
        case ID_MESH:select_plot_view(PLOT_VIEW_MESH);return 0;
        case ID_CONTOUR:select_plot_view(PLOT_VIEW_CONTOUR);return 0;
        default:break;
        }
        break;
    }
    case WM_APP_RUN_DONE:{
        run_result *result=(run_result*)lparam;wchar_t suffix[128];
        g_run_active=0;EnableWindow(g_run,TRUE);EnableWindow(g_stop,FALSE);
        if(g_worker_thread){CloseHandle(g_worker_thread);g_worker_thread=NULL;}
        if(result){
            if(result->output){console_text(result->output);free(result->output);}
            (void)swprintf(suffix,128,L"\r\n\r\n[Reaper exit code: %lu]\r\n",(unsigned long)result->exit_code);
            append_console(suffix);
            status_text(result->exit_code==0?L"Reaper завершил вычисление успешно.":L"Reaper вернул ненулевой код. Смотри консоль.");
            free(result);
        }
        return 0;
    }
    case WM_DRAWITEM: {
        const DRAWITEMSTRUCT *item=(const DRAWITEMSTRUCT*)lparam;
        if(item&&(item->CtlID==ID_OPEN||item->CtlID==ID_SAVE||item->CtlID==ID_RUN||
                  item->CtlID==ID_CSV||item->CtlID==ID_DEMO||item->CtlID==ID_CLEAR||
                  item->CtlID==ID_SURF||item->CtlID==ID_MESH||item->CtlID==ID_CONTOUR)) {
            draw_command_button(item); return TRUE;
        }
        break;
    }
    case WM_CTLCOLORSTATIC: {
        HDC dc=(HDC)wparam;
        HWND control=(HWND)lparam;
        if(control==g_nav_label||control==g_editor_label||control==g_plot_label||
           control==g_data_label||control==g_console_label) SetTextColor(dc,C_YELLOW);
        else SetTextColor(dc,C_MUTED);
        SetBkColor(dc,C_HEADER);
        return (LRESULT)g_header_brush;
    }
    case WM_CTLCOLOREDIT: {
        HDC dc=(HDC)wparam; HWND ctl=(HWND)lparam;
        SetTextColor(dc,C_TEXT);
        if(ctl==g_editor) { SetBkColor(dc,RGB(8,8,8)); return (LRESULT)g_work_brush; }
        SetBkColor(dc,C_PANEL); return (LRESULT)g_panel_brush;
    }
    case WM_PAINT: {
        PAINTSTRUCT ps; HDC dc=BeginPaint(window,&ps); RECT r,header;
        GetClientRect(window,&r); header=r; header.bottom=46;
        FillRect(dc,&r,g_page_brush); FillRect(dc,&header,g_header_brush);
        SetBkMode(dc,TRANSPARENT); SetTextColor(dc,C_YELLOW);
        SelectObject(dc,g_heading_font); TextOutW(dc,12,13,L"KASKAD",6);
        SetTextColor(dc,C_MUTED); SelectObject(dc,g_ui_font);
        TextOutW(dc,98,15,L"SCIENTIFIC COMPUTING / GUIDE MATRIX WORKBENCH",45);
        MoveToEx(dc,12,47,NULL); LineTo(dc,r.right-12,47);
        EndPaint(window,&ps); return 0;
    }
    case WM_CLOSE:
        if(g_run_active){MessageBoxW(window,L"Reaper ещё выполняет расчёт. Дождись результата перед закрытием Studio.",L"Kaskad Studio",MB_ICONINFORMATION|MB_OK);return 0;}
        DestroyWindow(window);return 0;
    case WM_DESTROY:
        free(g_x);free(g_y);
        if(g_ui_font)DeleteObject(g_ui_font);if(g_heading_font)DeleteObject(g_heading_font);
        if(g_mono_font)DeleteObject(g_mono_font);if(g_small_font)DeleteObject(g_small_font);if(g_title_font)DeleteObject(g_title_font);
        if(g_page_brush)DeleteObject(g_page_brush);if(g_panel_brush)DeleteObject(g_panel_brush);
        if(g_work_brush)DeleteObject(g_work_brush);if(g_header_brush)DeleteObject(g_header_brush);
        PostQuitMessage(0);return 0;
    default:return DefWindowProcW(window,message,wparam,lparam);
    }
    return DefWindowProcW(window,message,wparam,lparam);
}
int WINAPI WinMain(HINSTANCE instance,HINSTANCE previous,LPSTR command_line,int show)
{
    WNDCLASSW app_class,plot_class;
    MSG message;
    (void)previous;(void)command_line;
    g_page_brush=CreateSolidBrush(C_PAGE);g_header_brush=CreateSolidBrush(C_HEADER);
    g_panel_brush=CreateSolidBrush(C_PANEL);g_work_brush=CreateSolidBrush(C_WORK);
    g_ui_font=CreateFontW(-15,0,0,0,FW_NORMAL,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH|FF_DONTCARE,L"Segoe UI");
    g_heading_font=CreateFontW(-14,0,0,0,FW_SEMIBOLD,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH|FF_DONTCARE,L"Segoe UI");
    g_small_font=CreateFontW(-12,0,0,0,FW_NORMAL,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH|FF_DONTCARE,L"Segoe UI");
    g_title_font=CreateFontW(-28,0,0,0,FW_BOLD,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH|FF_DONTCARE,L"Segoe UI Semibold");
    g_mono_font=CreateFontW(-14,0,0,0,FW_NORMAL,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,FIXED_PITCH|FF_MODERN,L"Consolas");
    if(!g_page_brush||!g_header_brush||!g_panel_brush||!g_work_brush||!g_ui_font||!g_heading_font||!g_mono_font||!g_small_font||!g_title_font) return 2;
    ZeroMemory(&plot_class,sizeof(plot_class));plot_class.lpfnWndProc=plot_proc;plot_class.hInstance=instance;plot_class.hCursor=LoadCursorW(NULL,IDC_CROSS);plot_class.hbrBackground=g_panel_brush;plot_class.lpszClassName=PLOT_CLASS;
    if(!RegisterClassW(&plot_class))return 2;
    ZeroMemory(&app_class,sizeof(app_class));app_class.lpfnWndProc=app_proc;app_class.hInstance=instance;app_class.hCursor=LoadCursorW(NULL,IDC_ARROW);app_class.hbrBackground=g_page_brush;app_class.lpszClassName=APP_CLASS;
    if(!RegisterClassW(&app_class))return 2;
    g_main=CreateWindowExW(WS_EX_APPWINDOW,APP_CLASS,L"Kaskad | Scientific Studio v2.0",
        WS_POPUP|WS_THICKFRAME|WS_MINIMIZEBOX|WS_MAXIMIZEBOX|WS_SYSMENU|WS_CLIPCHILDREN,
        CW_USEDEFAULT,CW_USEDEFAULT,1680,1020,NULL,NULL,instance,NULL);
    if(!g_main)return 2;
    {
        ACCEL accel[3]={{FVIRTKEY,VK_F5,ID_RUN},{FVIRTKEY|FCONTROL,'O',ID_OPEN},{FVIRTKEY|FCONTROL,'S',ID_SAVE}};
        HACCEL keys=CreateAcceleratorTableW(accel,3);
        ShowWindow(g_main,show);UpdateWindow(g_main);
        while(GetMessageW(&message,NULL,0,0)>0) {
            if(!keys||!TranslateAcceleratorW(g_main,keys,&message)){TranslateMessage(&message);DispatchMessageW(&message);}
        }
        if(keys)DestroyAcceleratorTable(keys);
    }
    return (int)message.wParam;
}
