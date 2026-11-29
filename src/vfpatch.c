/* Patcheur VF pour "Am I Nima" - applique uniquement des differences (aucun fichier du jeu n'est redistribue).
   Licence : MIT. Compilation : gcc -O2 -o vfpatch vfpatch.c  (Windows : x86_64-w64-mingw32-gcc -O2 -static ...) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint8_t u8; typedef uint32_t u32; typedef uint64_t u64; typedef int64_t i64;

static void die(const char*m,const char*a){fprintf(stderr,"\nERREUR : %s %s\n",m,a?a:"");exit(1);}
static u32 crc_t[256];
static void crc_init(void){for(u32 i=0;i<256;i++){u32 c=i;for(int k=0;k<8;k++)c=c&1?0xEDB88320u^(c>>1):c>>1;crc_t[i]=c;}}
static u32 crc_up(u32 c,const u8*p,size_t n){c=~c;while(n--)c=crc_t[(c^*p++)&255]^(c>>8);return ~c;}
static u8* rd_all(const char*p,size_t*n){FILE*f=fopen(p,"rb");if(!f)die("fichier introuvable :",p);fseek(f,0,SEEK_END);long s=ftell(f);fseek(f,0,SEEK_SET);u8*b=malloc(s?s:1);if(fread(b,1,s,f)!=(size_t)s)die("lecture impossible :",p);fclose(f);*n=s;return b;}
static int exists(const char*p){FILE*f=fopen(p,"rb");if(f){fclose(f);return 1;}return 0;}
static void wr_all(const char*p,const u8*b,size_t n){FILE*f=fopen(p,"wb");if(!f)die("ecriture impossible (jeu ouvert ? droits ?) :",p);if(fwrite(b,1,n,f)!=n)die("ecriture incomplete :",p);fclose(f);}
static u32 file_crc(const char*p,u64*sz){FILE*f=fopen(p,"rb");if(!f)die("fichier introuvable :",p);static u8 buf[1<<20];u32 c=0;size_t n;u64 t=0;while((n=fread(buf,1,sizeof buf,f))>0){c=crc_up(c,buf,n);t+=n;}fclose(f);*sz=t;return c;}
static void copy_file(const char*a,const char*b){FILE*f=fopen(a,"rb");if(!f)die("fichier introuvable :",a);FILE*g=fopen(b,"wb");if(!g)die("ecriture impossible :",b);static u8 buf[1<<20];size_t n;while((n=fread(buf,1,sizeof buf,f))>0)if(fwrite(buf,1,n,g)!=n)die("disque plein ?",b);fclose(f);fclose(g);}

/* --- lecture du fichier .patch --- */
static const u8*P;static size_t pp;
static u32 g32(void){u32 v;memcpy(&v,P+pp,4);pp+=4;return v;}
static u64 g64(void){u64 v;memcpy(&v,P+pp,8);pp+=8;return v;}
static u8 g8(void){return P[pp++];}
static char* gstr(void){u32 n=g32();char*s=malloc(n+1);memcpy(s,P+pp,n);s[n]=0;pp+=n;return s;}

/* application d'un delta : ops C(copie ancien) D(ancien+diff) I(insertion) */
static u8* apply_delta(const u8*old,size_t oldn,size_t newn){
  u8*out=malloc(newn?newn:1);size_t o=0;u32 nops=g32();
  for(u32 i=0;i<nops;i++){u8 t=g8();
    if(t=='C'){u64 po=g64();u32 l=g32();if(po+l>oldn||o+l>newn)die("delta corrompu","");memcpy(out+o,old+po,l);o+=l;}
    else if(t=='D'){u64 po=g64();u32 l=g32();if(po+l>oldn||o+l>newn)die("delta corrompu","");for(u32 k=0;k<l;k++)out[o+k]=old[po+k]+P[pp+k];pp+=l;o+=l;}
    else if(t=='I'){u32 l=g32();if(o+l>newn)die("delta corrompu","");memcpy(out+o,P+pp,l);pp+=l;o+=l;}
    else die("delta corrompu","");}
  if(o!=newn)die("taille inattendue","");return out;}

/* --- LZ4 (decompression de bloc) --- */
static void lz4_dec(const u8*s,size_t sn,u8*d,size_t dn){size_t i=0,o=0;
  while(i<sn){u8 tk=s[i++];size_t l=tk>>4;if(l==15){u8 b;do{b=s[i++];l+=b;}while(b==255);}
    if(o+l>dn||i+l>sn)die("bloc LZ4 invalide","");memcpy(d+o,s+i,l);i+=l;o+=l;if(i>=sn)break;
    size_t off=s[i]|(s[i+1]<<8);i+=2;size_t m=tk&15;if(m==15){u8 b;do{b=s[i++];m+=b;}while(b==255);}m+=4;
    if(off==0||off>o||o+m>dn)die("bloc LZ4 invalide","");for(size_t k=0;k<m;k++){d[o]=d[o-off];o++;}}
  if(o!=dn)die("bloc LZ4 : taille incorrecte","");}

typedef struct{u32 us,cs;uint16_t fl;}Blk;
typedef struct{i64 off,size;u32 fl;char name[128];}Node;
static u32 be32(const u8*p){return(u32)p[0]<<24|p[1]<<16|p[2]<<8|p[3];}
static i64 be64(const u8*p){return((i64)be32(p)<<32)|be32(p+4);}
static void pb32(u8*p,u32 v){p[0]=v>>24;p[1]=v>>16;p[2]=v>>8;p[3]=v;}
static void pb64(u8*p,i64 v){pb32(p,(u32)((u64)v>>32));pb32(p+4,(u32)v);}

/* patch de data.unity3d (UnityFS v8) : on ajoute les noeuds modifies a la fin, en blocs non compresses */
static void patch_unityfs(const char*src,const char*dst,u32 nnodes){
  size_t n;u8*h=malloc(1<<16);FILE*f=fopen(src,"rb");if(!f)die("fichier introuvable :",src);
  size_t hl=fread(h,1,1<<16,f);if(memcmp(h,"UnityFS\0",8))die("pas un fichier UnityFS :",src);
  size_t p=8+4;p+=strlen((char*)h+p)+1;p+=strlen((char*)h+p)+1;
  i64 total=be64(h+p);u32 cbi=be32(h+p+8),ubi=be32(h+p+12),flags=be32(h+p+16);p+=20;
  if((flags&0x3f)!=2&&(flags&0x3f)!=3)die("version de fichier inattendue","");
  if(flags&0x80)die("version de fichier inattendue","");
  size_t bis=(flags&0x200)?((p+15)/16*16):p;
  u8*cb=malloc(cbi);fseek(f,bis,SEEK_SET);if(fread(cb,1,cbi,f)!=cbi)die("lecture","");
  u8*bi=malloc(ubi);lz4_dec(cb,cbi,bi,ubi);
  u32 nb=be32(bi+16);Blk*bl=malloc(sizeof(Blk)*nb);u64 tu=0,tc=0;
  for(u32 i=0;i<nb;i++){bl[i].us=be32(bi+20+i*10);bl[i].cs=be32(bi+24+i*10);bl[i].fl=bi[28+i*10]<<8|bi[29+i*10];tu+=bl[i].us;tc+=bl[i].cs;}
  size_t q=20+nb*10;u32 nn=be32(bi+q);q+=4;Node*nd=calloc(nn,sizeof(Node));
  for(u32 i=0;i<nn;i++){nd[i].off=be64(bi+q);nd[i].size=be64(bi+q+8);nd[i].fl=be32(bi+q+16);q+=20;strncpy(nd[i].name,(char*)bi+q,127);q+=strlen((char*)bi+q)+1;}
  size_t datastart=(bis+cbi+15)/16*16;
  /* offsets compresses des blocs */
  u64*co=malloc(8*(nb+1));co[0]=0;for(u32 i=0;i<nb;i++)co[i+1]=co[i]+bl[i].cs;
  u64*uo=malloc(8*(nb+1));uo[0]=0;for(u32 i=0;i<nb;i++)uo[i+1]=uo[i]+bl[i].us;
  /* noeuds modifies */
  u8**newd=malloc(sizeof(u8*)*nnodes);size_t*newn=malloc(sizeof(size_t)*nnodes);int*idx=malloc(sizeof(int)*nnodes);
  for(u32 k=0;k<nnodes;k++){char*nm=gstr();u32 expcrc=g32();u64 nsz=g64();int ix=-1;for(u32 i=0;i<nn;i++)if(!strcmp(nd[i].name,nm))ix=i;
    if(ix<0)die("noeud introuvable dans le jeu :",nm);idx[k]=ix;
    u8*old=malloc(nd[ix].size);u64 a=nd[ix].off,b=a+nd[ix].size;
    for(u32 i=0;i<nb;i++){if(uo[i+1]<=a||uo[i]>=b)continue;u8*ub=malloc(bl[i].us);u8*cbk=malloc(bl[i].cs);
      fseek(f,datastart+co[i],SEEK_SET);if(fread(cbk,1,bl[i].cs,f)!=bl[i].cs)die("lecture","");
      int c=bl[i].fl&0x3f;if(c==0)memcpy(ub,cbk,bl[i].cs);else if(c==2||c==3)lz4_dec(cbk,bl[i].cs,ub,bl[i].us);else die("compression inconnue","");
      u64 s=a>uo[i]?a:uo[i],e=b<uo[i+1]?b:uo[i+1];memcpy(old+(s-a),ub+(s-uo[i]),e-s);free(ub);free(cbk);}
    newd[k]=apply_delta(old,nd[ix].size,nsz);newn[k]=nsz;free(old);
    if(crc_up(0,newd[k],nsz)!=expcrc)die("verification du noeud echouee :",nm);
    printf("  noeud %s : OK\n",nm);}
  /* nouveau blockinfo */
  const u32 CH=131072;u32 addb=0;for(u32 k=0;k<nnodes;k++)addb+=(newn[k]+CH-1)/CH;
  u32 nb2=nb+addb;size_t bisz=20+nb2*10+4;for(u32 i=0;i<nn;i++)bisz+=20+strlen(nd[i].name)+1;
  u8*nbi=calloc(bisz,1);memcpy(nbi,bi,16);pb32(nbi+16,nb2);memcpy(nbi+20,bi+20,nb*10);
  u64 cur=tu;u32 bi_=nb;u8**ptrs=0;(void)ptrs;
  u64*nodeoff=malloc(8*nnodes);
  for(u32 k=0;k<nnodes;k++){nodeoff[k]=cur;cur+=newn[k];size_t r=newn[k];while(r){u32 l=r>CH?CH:r;pb32(nbi+20+bi_*10,l);pb32(nbi+24+bi_*10,l);nbi[28+bi_*10]=0;nbi[29+bi_*10]=0;bi_++;r-=l;}}
  size_t w=20+nb2*10;pb32(nbi+w,nn);w+=4;
  for(u32 i=0;i<nn;i++){i64 o=nd[i].off,s=nd[i].size;u32 fl=nd[i].fl;for(u32 k=0;k<nnodes;k++)if(idx[k]==(int)i){o=nodeoff[k];s=newn[k];}
    pb64(nbi+w,o);pb64(nbi+w+8,s);pb32(nbi+w+16,fl);w+=20;size_t L=strlen(nd[i].name)+1;memcpy(nbi+w,nd[i].name,L);w+=L;}
  /* en-tete */
  u8 hd[512];size_t hp=p-20;memcpy(hd,h,hp);
  size_t hh=hp+20;size_t hlen=(hh+15)/16*16;
  u64 outsz=((hlen+bisz+15)/16*16)+tc+(cur-tu);
  pb64(hd+hp,(i64)outsz);pb32(hd+hp+8,(u32)bisz);pb32(hd+hp+12,(u32)bisz);pb32(hd+hp+16,(flags&~0x3fu));
  memset(hd+hh,0,hlen-hh);
  FILE*g=fopen(dst,"wb");if(!g)die("ecriture impossible (jeu ouvert ?) :",dst);
  fwrite(hd,1,hlen,g);fwrite(nbi,1,bisz,g);{size_t t=hlen+bisz;while(t%16){fputc(0,g);t++;}}
  fseek(f,datastart,SEEK_SET);{static u8 buf[1<<20];u64 rem=tc;while(rem){size_t l=rem>sizeof buf?sizeof buf:rem;if(fread(buf,1,l,f)!=l)die("lecture","");if(fwrite(buf,1,l,g)!=l)die("disque plein ?",dst);rem-=l;}}
  for(u32 k=0;k<nnodes;k++)if(fwrite(newd[k],1,newn[k],g)!=newn[k])die("disque plein ?",dst);
  fclose(g);fclose(f);(void)n;}

int main(int argc,char**argv){
  crc_init();
  if(argc<4){printf("usage : vfpatch install|uninstall <dossier 'Am I Nima_Data'> <fichier.patch>\n");return 2;}
  int un=!strcmp(argv[1],"uninstall");const char*root=argv[2];size_t pn;P=rd_all(argv[3],&pn);
  if(pn<8||memcmp(P,"NVFP0001",8))die("fichier patch invalide","");pp=8;
  u32 nf=g32();char path[1024],bak[1100],tmp[1100];
  char**names=malloc(sizeof(char*)*nf);for(u32 i=0;i<nf;i++)names[i]=gstr();
  if(un){for(u32 i=0;i<nf;i++){snprintf(path,sizeof path,"%s/%s",root,names[i]);snprintf(bak,sizeof bak,"%s.backup_vf",path);printf("%s\n",names[i]);
      if(exists(bak)){remove(path);if(rename(bak,path))die("restauration impossible :",path);printf("  restaure\n");}else printf("  rien a restaurer\n");}
    printf("\nMod desinstalle.\n");return 0;}
  for(u32 i=0;i<nf;i++){u8 kind=g8();u32 ocrc=g32();u64 osz=g64();u32 ncrc=g32();u64 nsz=g64();
    snprintf(path,sizeof path,"%s/%s",root,names[i]);snprintf(bak,sizeof bak,"%s.backup_vf",path);snprintf(tmp,sizeof tmp,"%s.vf_tmp",path);
    printf("%s\n",names[i]);fflush(stdout);
    const char*src=exists(bak)?bak:path;u64 sz;u32 c=file_crc(src,&sz);
    if(c!=ocrc||sz!=osz){fprintf(stderr,"\nERREUR : ce fichier ne correspond pas a la version attendue du jeu :\n  %s\nVerifie l'integrite des fichiers du jeu dans Steam, puis relance l'installation.\n",names[i]);return 1;}
    if(src==path){copy_file(path,bak);printf("  sauvegarde creee\n");}
    if(kind==1){size_t on;u8*old=rd_all(bak,&on);u8*nw=apply_delta(old,on,nsz);if(crc_up(0,nw,nsz)!=ncrc)die("verification echouee :",names[i]);wr_all(tmp,nw,nsz);free(old);free(nw);}
    else{u32 nnodes=g32();patch_unityfs(bak,tmp,nnodes);}
    remove(path);if(rename(tmp,path))die("remplacement impossible :",path);printf("  OK\n");}
  printf("\nInstallation terminee. Lance le jeu !\n");return 0;}
