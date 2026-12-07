#include "kaskad/research_search.h"
#include <ctype.h>
#include <stdio.h>
#include <string.h>
static size_t bounded_length(const char *v,size_t cap){size_t n=0u;if(!v)return cap;while(n<cap&&v[n]!='\0')++n;return n;}
static void set_error(char*d,size_t cap,const char*m){if(d&&cap)(void)snprintf(d,cap,"%s",m);}
static int contains_folded_ascii(const char*t,const char*q){size_t i,j;if(!t||!q)return 0;for(i=0u;t[i];++i){for(j=0u;q[j];++j){unsigned char a=(unsigned char)t[i+j],b=(unsigned char)q[j];if(!a)break;if(a<0x80u&&b<0x80u){if(tolower(a)!=tolower(b))break;}else if(a!=b)break;}if(!q[j])return 1;}return 0;}
kaskad_search_result kaskad_search_file(const char*path,const char*query,kaskad_search_hit*hits,size_t cap,kaskad_search_summary*summary,char*error,size_t error_cap){
 FILE*f;char line[KASKAD_SEARCH_LINE_CAP+2u];size_t qlen,plen,found=0u;uint64_t number=0u;
 if(!summary||(hits==NULL&&cap!=0u)){set_error(error,error_cap,"Invalid output arguments.");return KASKAD_SEARCH_INVALID_ARGUMENT;}
 memset(summary,0,sizeof(*summary));set_error(error,error_cap,"");plen=bounded_length(path,KASKAD_SEARCH_PATH_CAP);qlen=bounded_length(query,KASKAD_SEARCH_QUERY_CAP);
 if(!plen||plen>=KASKAD_SEARCH_PATH_CAP||!qlen||qlen>=KASKAD_SEARCH_QUERY_CAP){set_error(error,error_cap,"Path and query must be non-empty and within limits.");return KASKAD_SEARCH_INVALID_ARGUMENT;}
 f=fopen(path,"rb");if(!f){set_error(error,error_cap,"Could not open selected file.");return KASKAD_SEARCH_OPEN_FAILED;}
 while(fgets(line,(int)sizeof(line),f)!=NULL){size_t n;++number;++summary->lines_read;n=strlen(line);
  if(n&&line[n-1u]!='\n'&&!feof(f)){int ch;while((ch=fgetc(f))!=EOF&&ch!='\n'){}++summary->overlong_lines_skipped;continue;}
  while(n&&(line[n-1u]=='\n'||line[n-1u]=='\r'))line[--n]='\0';
  if(contains_folded_ascii(line,query)){if(hits&&found<cap){kaskad_search_hit*h=&hits[found];memset(h,0,sizeof(*h));(void)snprintf(h->path,sizeof(h->path),"%s",path);(void)snprintf(h->snippet,sizeof(h->snippet),"%s",line);h->line_number=number;}++found;}
 }
 if(ferror(f)){(void)fclose(f);summary->total_hits=found;summary->stored_hits=hits?(found<cap?found:cap):0u;set_error(error,error_cap,"Read error while scanning file.");return KASKAD_SEARCH_READ_FAILED;}
 (void)fclose(f);summary->total_hits=found;summary->stored_hits=hits?(found<cap?found:cap):0u;
 if(found>cap){set_error(error,error_cap,"Result buffer is too small; full match count is in summary.");return KASKAD_SEARCH_BUFFER_TOO_SMALL;}
 return KASKAD_SEARCH_OK;
}
const char*kaskad_search_result_name(kaskad_search_result r){switch(r){case KASKAD_SEARCH_OK:return "ok";case KASKAD_SEARCH_INVALID_ARGUMENT:return "invalid-argument";case KASKAD_SEARCH_OPEN_FAILED:return "open-failed";case KASKAD_SEARCH_READ_FAILED:return "read-failed";case KASKAD_SEARCH_BUFFER_TOO_SMALL:return "buffer-too-small";default:return "unknown";}}
