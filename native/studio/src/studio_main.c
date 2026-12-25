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

#include "plot_engine.h"
#include "kaskad_studio/k3_workspace.h"

enum {
    ID_PROJECT=2001, ID_EDITOR=2002, ID_CONSOLE=2003, ID_DATA=2004,
    ID_OPEN=2010, ID_SAVE=2011, ID_RUN=2012, ID_CSV=2013, ID_DEMO=2014,
    ID_STATUS=2015, ID_CLEAR=2016, ID_PLOT=2017,
    ID_K3_LEFT=2020, ID_K3_OPERATION=2021, ID_K3_RIGHT=2022,
    ID_K3_RUN=2023, ID_K3_OUTPUT=2024, WM_APP_RUN_DONE=WM_APP+31
};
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
static HWND g_k3_left,g_k3_operation,g_k3_right,g_k3_run,g_k3_output;
static HFONT g_ui_font,g_heading_font,g_mono_font;
static HBRUSH g_page_brush,g_panel_brush,g_work_brush,g_header_brush;
static wchar_t g_source_path[32768];
static double *g_x,*g_y;
static size_t g_count;
static ksp_series g_series;
static ksp_bounds g_bounds;
static int g_plot_ready,g_run_active;
static HANDLE g_worker_thread;

static void status_text(const wchar_t *text)
{
    if(g_status) SetWindowTextW(g_status,text?text:L"");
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
    size_t i;
    double x[160],y[160];
    for(i=0;i<160u;i++) { x[i]=(double)i/20.0; y[i]=sin(x[i])*exp(-x[i]/12.0); }
    (void)set_plot_data(x,y,160u,"damped wave");
    SetWindowTextW(g_data,L"DEMO SERIES\r\nx: 0 .. 7.95\r\ny: exp(-x/12) * sin(x)\r\n160 finite samples\r\n");
    status_text(L"Demo series loaded. Click a plotted point to inspect it.");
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
static void draw_plot(HWND window,HDC dc)
{
    RECT rect;
    HPEN axis_pen,grid_pen,line_pen,old_pen;
    HFONT old_font;
    ksp_viewport viewport;
    size_t i;
    double ticks[16];
    size_t xt,yt;
    wchar_t label[64];
    GetClientRect(window,&rect);
    FillRect(dc,&rect,g_panel_brush);
    SetBkMode(dc,TRANSPARENT);
    old_font=(HFONT)SelectObject(dc,g_mono_font);
    SetTextColor(dc,C_MUTED);
    if(!g_plot_ready) {
        TextOutW(dc,24,24,L"Open a CSV file or press DEMO PLOT.",35);
        TextOutW(dc,24,48,L"Scientific chart surface / native GDI",36);
        SelectObject(dc,old_font); return;
    }
    viewport.left=0; viewport.top=0; viewport.width=rect.right; viewport.height=rect.bottom;
    viewport.padding_left=64; viewport.padding_top=24; viewport.padding_right=20; viewport.padding_bottom=48;
    grid_pen=CreatePen(PS_SOLID,1,C_BORDER); axis_pen=CreatePen(PS_SOLID,1,C_MUTED);
    line_pen=CreatePen(PS_SOLID,2,C_YELLOW);
    old_pen=(HPEN)SelectObject(dc,grid_pen);
    xt=ksp_nice_ticks(g_bounds.x_min,g_bounds.x_max,6u,ticks,16u);
    for(i=0u;i<xt;i++) {
        ksp_pixel p;
        if(ksp_map_point(&g_bounds,&viewport,ticks[i],g_bounds.y_min,&p)==KSP_OK) {
            MoveToEx(dc,p.x,viewport.padding_top,NULL); LineTo(dc,p.x,rect.bottom-viewport.padding_bottom);
            (void)swprintf(label,64,L"%.4g",ticks[i]);
            TextOutW(dc,p.x-22,rect.bottom-viewport.padding_bottom+8,label,(int)wcslen(label));
        }
    }
    yt=ksp_nice_ticks(g_bounds.y_min,g_bounds.y_max,6u,ticks,16u);
    for(i=0u;i<yt;i++) {
        ksp_pixel p;
        if(ksp_map_point(&g_bounds,&viewport,g_bounds.x_min,ticks[i],&p)==KSP_OK) {
            MoveToEx(dc,viewport.padding_left,p.y,NULL); LineTo(dc,rect.right-viewport.padding_right,p.y);
            (void)swprintf(label,64,L"%.4g",ticks[i]);
            TextOutW(dc,8,p.y-8,label,(int)wcslen(label));
        }
    }
    SelectObject(dc,axis_pen);
    MoveToEx(dc,viewport.padding_left,viewport.padding_top,NULL);
    LineTo(dc,viewport.padding_left,rect.bottom-viewport.padding_bottom);
    LineTo(dc,rect.right-viewport.padding_right,rect.bottom-viewport.padding_bottom);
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
    SelectObject(dc,old_pen); DeleteObject(grid_pen); DeleteObject(axis_pen); DeleteObject(line_pen);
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
        v.left=0;v.top=0;v.width=r.right;v.height=r.bottom;v.padding_left=64;v.padding_top=24;v.padding_right=20;v.padding_bottom=48;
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
static void layout_controls(HWND window)
{
    RECT r;
    int w,h,left=194,bottom=198,gap=10,content_w,half,work_top=142;
    int k3_x=left+gap;
    int output_x=k3_x+610;
    int output_width=w-output_x-12;

    GetClientRect(window,&r); w=r.right; h=r.bottom;
    output_width=w-output_x-12;
    if(output_width<120) output_width=120;

    MoveWindow(g_open,12,56,76,34,TRUE); MoveWindow(g_save,94,56,76,34,TRUE);
    MoveWindow(g_run,176,56,96,34,TRUE); MoveWindow(g_csv,278,56,112,34,TRUE);
    MoveWindow(g_demo,396,56,110,34,TRUE); MoveWindow(g_clear,512,56,76,34,TRUE);
    MoveWindow(g_status,602,56,(w>620?w-614:100),34,TRUE);

    MoveWindow(g_k3_left,k3_x,101,164,31,TRUE);
    MoveWindow(g_k3_operation,k3_x+171,101,122,160,TRUE);
    MoveWindow(g_k3_right,k3_x+300,101,164,31,TRUE);
    MoveWindow(g_k3_run,k3_x+471,101,130,31,TRUE);
    MoveWindow(g_k3_output,output_x,101,output_width,31,TRUE);

    MoveWindow(g_nav,12,work_top,left,h-work_top-12,TRUE);
    content_w=w-left-3*gap; half=(content_w-2*gap)/2;
    MoveWindow(g_editor,left+gap,work_top,half,h-bottom-work_top,TRUE);
    MoveWindow(g_plot,left+2*gap+half,work_top,half,h-bottom-work_top,TRUE);
    MoveWindow(g_data,left+gap,h-bottom+gap,half,bottom-gap-14,TRUE);
    MoveWindow(g_console,left+2*gap+half,h-bottom+gap,half,bottom-gap-14,TRUE);
}
static HWND make_edit(HWND parent,int id,DWORD style)
{
    return CreateWindowExW(WS_EX_CLIENTEDGE,L"EDIT",L"",WS_CHILD|WS_VISIBLE|style,
        0,0,100,100,parent,(HMENU)(INT_PTR)id,GetModuleHandleW(NULL),NULL);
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

static void create_controls(HWND window)
{
    HINSTANCE instance=GetModuleHandleW(NULL);
    g_open=CreateWindowW(L"BUTTON",L"OPEN",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,76,34,window,(HMENU)(INT_PTR)ID_OPEN,instance,NULL);
    g_save=CreateWindowW(L"BUTTON",L"SAVE",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,76,34,window,(HMENU)(INT_PTR)ID_SAVE,instance,NULL);
    g_run=CreateWindowW(L"BUTTON",L"RUN F5",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,96,34,window,(HMENU)(INT_PTR)ID_RUN,instance,NULL);
    g_csv=CreateWindowW(L"BUTTON",L"IMPORT CSV",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,112,34,window,(HMENU)(INT_PTR)ID_CSV,instance,NULL);
    g_demo=CreateWindowW(L"BUTTON",L"DEMO PLOT",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,110,34,window,(HMENU)(INT_PTR)ID_DEMO,instance,NULL);
    g_clear=CreateWindowW(L"BUTTON",L"CLEAR LOG",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,76,34,window,(HMENU)(INT_PTR)ID_CLEAR,instance,NULL);
    g_status=CreateWindowW(L"STATIC",L"KASKAD STUDIO / READY",WS_CHILD|WS_VISIBLE|SS_CENTERIMAGE,0,0,100,34,window,(HMENU)(INT_PTR)ID_STATUS,instance,NULL);
    g_k3_left=make_edit(window,ID_K3_LEFT,ES_AUTOHSCROLL);
    g_k3_operation=CreateWindowW(L"COMBOBOX",L"",WS_CHILD|WS_VISIBLE|CBS_DROPDOWNLIST|WS_VSCROLL,0,0,122,160,window,(HMENU)(INT_PTR)ID_K3_OPERATION,instance,NULL);
    g_k3_right=make_edit(window,ID_K3_RIGHT,ES_AUTOHSCROLL);
    g_k3_run=CreateWindowW(L"BUTTON",L"RUN K3",WS_CHILD|WS_VISIBLE|BS_OWNERDRAW,0,0,130,31,window,(HMENU)(INT_PTR)ID_K3_RUN,instance,NULL);
    g_k3_output=make_edit(window,ID_K3_OUTPUT,ES_AUTOHSCROLL|ES_READONLY);
    (void)SendMessageW(g_k3_operation,CB_ADDSTRING,0,(LPARAM)L"Add (+)");
    (void)SendMessageW(g_k3_operation,CB_ADDSTRING,0,(LPARAM)L"Subtract (-)");
    (void)SendMessageW(g_k3_operation,CB_ADDSTRING,0,(LPARAM)L"Multiply (*)");
    (void)SendMessageW(g_k3_operation,CB_ADDSTRING,0,(LPARAM)L"Compare");
    (void)SendMessageW(g_k3_operation,CB_SETCURSEL,0,0);
    SetWindowTextW(g_k3_left,L"1k");
    SetWindowTextW(g_k3_right,L"1");
    SetWindowTextW(g_k3_output,L"Exact radix-1000 arithmetic");
    g_nav=make_edit(window,ID_PROJECT,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_editor=make_edit(window,ID_EDITOR,ES_MULTILINE|ES_AUTOVSCROLL|ES_WANTRETURN|WS_VSCROLL|WS_HSCROLL);
    g_console=make_edit(window,ID_CONSOLE,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_data=make_edit(window,ID_DATA,ES_MULTILINE|ES_READONLY|ES_AUTOVSCROLL|WS_VSCROLL);
    g_plot=CreateWindowExW(WS_EX_CLIENTEDGE,PLOT_CLASS,L"",WS_CHILD|WS_VISIBLE,0,0,100,100,window,(HMENU)(INT_PTR)ID_PLOT,instance,NULL);
    SetWindowTextW(g_nav,L"KASKAD MAT STUDIO\r\n\r\nRESEARCH\r\n  K3 Exact Arithmetic\r\n  Reaper Workspace\r\n  Datasets\r\n  Experiments\r\n  Figures\r\n  Reports\r\n\r\nCOMPUTE\r\n  Typed Arrays\r\n  Dense Matrices\r\n  Sparse CSR\r\n  Statistics\r\n  Adaptive ODE\r\n  Optimization\r\n\r\nVISUALIZATION\r\n  Plot Engine / 2D\r\n\r\nFinite computation is evidence, not proof.");
    SetWindowTextW(g_editor,L"# Kaskad Mat Studio / Reaper\r\n# ASCII-first source. Research records remain canonical in Kaskad.\r\n# A passing computation does not promote a claim to a theorem.\r\n\r\nmake values := [1, 2, 3, 4, 5]\r\nemit values :: sum\r\n");
    SetWindowTextW(g_data,L"COMPUTATIONAL EVIDENCE\r\n\r\nImport a bounded CSV file to preview the first two numeric columns and plot them.\r\nKeep datasets, units and source provenance with the research record.\r\n");
    SetWindowTextW(g_console,L"REAPER OUTPUT\r\n\r\nF5 / RUN executes the saved .rpr source through the installed Reaper CLI.\r\nThis compatibility execution path is separate from mathematical proof status.\r\n");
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
    SendMessageW(g_k3_left,WM_SETFONT,(WPARAM)g_mono_font,TRUE);
    SendMessageW(g_k3_operation,WM_SETFONT,(WPARAM)g_ui_font,TRUE);
    SendMessageW(g_k3_right,WM_SETFONT,(WPARAM)g_mono_font,TRUE);
    SendMessageW(g_k3_run,WM_SETFONT,(WPARAM)g_heading_font,TRUE);
    SendMessageW(g_k3_output,WM_SETFONT,(WPARAM)g_mono_font,TRUE);
}
static void draw_command_button(const DRAWITEMSTRUCT *item)
{
    RECT rect,focus;
    HBRUSH fill,border;
    COLORREF background,foreground;
    HFONT old_font;
    wchar_t label[96];
    int pressed;
    if(!item||!item->hwndItem||!item->hDC) return;
    rect=item->rcItem; focus=rect;
    pressed=(item->itemState&ODS_SELECTED)!=0;
    background=(item->CtlID==ID_RUN||item->CtlID==ID_K3_RUN)?C_YELLOW:C_RAISED;
    foreground=(item->CtlID==ID_RUN||item->CtlID==ID_K3_RUN)?C_PAGE:C_TEXT;
    if(pressed) background=(item->CtlID==ID_RUN||item->CtlID==ID_K3_RUN)?RGB(220,195,0):C_BORDER;
    if((item->itemState&ODS_DISABLED)!=0) { background=C_PANEL; foreground=C_MUTED; }
    fill=CreateSolidBrush(background);
    border=CreateSolidBrush((item->CtlID==ID_RUN||item->CtlID==ID_K3_RUN)?C_YELLOW:C_BORDER);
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
    switch(message) {
    case WM_GETMINMAXINFO: {
        MINMAXINFO *limits=(MINMAXINFO*)lparam;
        if(limits){limits->ptMinTrackSize.x=1100;limits->ptMinTrackSize.y=720;}
        return 0;
    }
    case WM_CREATE:
        create_controls(window); layout_controls(window); return 0;
    case WM_SIZE:layout_controls(window); return 0;
    case WM_COMMAND:
        switch(LOWORD(wparam)) {
        case ID_OPEN:choose_and_open();return 0;
        case ID_SAVE:
            if(g_source_path[0]==L'\0'&&!save_source_dialog())return 0;
            status_text(save_editor_file()?L"Source saved.":L"Save failed.");return 0;
        case ID_RUN:run_source();return 0;
        case ID_CSV:if(!import_csv())status_text(L"CSV import failed: expected at least two numeric columns.");return 0;
        case ID_DEMO:load_demo_plot();return 0;
        case ID_CLEAR:console_text(L"Console cleared.\r\n");return 0;
        case ID_K3_RUN:run_k3_calculation();return 0;
        default:break;
        } break;
    case WM_APP_RUN_DONE: {
        run_result *result=(run_result*)lparam;
        wchar_t suffix[128];
        g_run_active=0; EnableWindow(g_run,TRUE);
        if(result) {
            if(result->output) { console_text(result->output); free(result->output); }
            (void)swprintf(suffix,128,L"\r\n\r\n[Reaper exit code: %lu]\r\n",(unsigned long)result->exit_code);
            append_console(suffix);
            status_text(result->exit_code==0?L"Reaper finished successfully.":L"Reaper returned a non-zero exit code. See console.");
            free(result);
        }
        return 0;
    }
    case WM_DRAWITEM: {
        const DRAWITEMSTRUCT *item=(const DRAWITEMSTRUCT*)lparam;
        if(item&&(item->CtlID==ID_OPEN||item->CtlID==ID_SAVE||item->CtlID==ID_RUN||item->CtlID==ID_CSV||item->CtlID==ID_DEMO||item->CtlID==ID_CLEAR||item->CtlID==ID_K3_RUN)) {
            draw_command_button(item); return TRUE;
        }
        break;
    }
    case WM_CTLCOLORSTATIC: {
        HDC dc=(HDC)wparam; SetTextColor(dc,C_MUTED); SetBkColor(dc,C_HEADER); return (LRESULT)g_header_brush;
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
        TextOutW(dc,98,15,L"SCIENTIFIC COMPUTING / REAPER WORKSPACE",39);
        MoveToEx(dc,12,47,NULL); LineTo(dc,r.right-12,47);
        EndPaint(window,&ps); return 0;
    }
    case WM_CLOSE:
        if(g_run_active){MessageBoxW(window,L"Reaper is still running. Wait for its result before closing Studio.",L"Kaskad Studio",MB_ICONINFORMATION|MB_OK);return 0;}
        DestroyWindow(window);return 0;
    case WM_DESTROY:
        free(g_x); free(g_y);
        if(g_ui_font)DeleteObject(g_ui_font);if(g_heading_font)DeleteObject(g_heading_font);
        if(g_mono_font)DeleteObject(g_mono_font);
        if(g_page_brush)DeleteObject(g_page_brush);if(g_panel_brush)DeleteObject(g_panel_brush);
        if(g_work_brush)DeleteObject(g_work_brush);if(g_header_brush)DeleteObject(g_header_brush);
        PostQuitMessage(0); return 0;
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
    g_mono_font=CreateFontW(-14,0,0,0,FW_NORMAL,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,FIXED_PITCH|FF_MODERN,L"Consolas");
    if(!g_page_brush||!g_header_brush||!g_panel_brush||!g_work_brush||!g_ui_font||!g_heading_font||!g_mono_font) return 2;
    ZeroMemory(&plot_class,sizeof(plot_class));plot_class.lpfnWndProc=plot_proc;plot_class.hInstance=instance;plot_class.hCursor=LoadCursorW(NULL,IDC_CROSS);plot_class.hbrBackground=g_panel_brush;plot_class.lpszClassName=PLOT_CLASS;
    if(!RegisterClassW(&plot_class))return 2;
    ZeroMemory(&app_class,sizeof(app_class));app_class.lpfnWndProc=app_proc;app_class.hInstance=instance;app_class.hCursor=LoadCursorW(NULL,IDC_ARROW);app_class.hbrBackground=g_page_brush;app_class.lpszClassName=APP_CLASS;
    if(!RegisterClassW(&app_class))return 2;
    g_main=CreateWindowExW(0,APP_CLASS,L"Kaskad Mat Studio 2027 | Scientific Research",WS_OVERLAPPEDWINDOW|WS_CLIPCHILDREN,CW_USEDEFAULT,CW_USEDEFAULT,1500,960,NULL,NULL,instance,NULL);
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
