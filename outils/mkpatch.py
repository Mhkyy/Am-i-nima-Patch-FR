import re,bz2,struct,zlib,sys,os,bsdiff4
def offtin(b):
    y=struct.unpack('<Q',b)[0]
    return -(y&0x7fffffffffffffff) if y>>63 else y
def to_ops(patch):
    assert patch[:8]==b'BSDIFF40'
    xl,yl,newsize=offtin(patch[8:16]),offtin(patch[16:24]),offtin(patch[24:32])
    ctrl=bz2.decompress(patch[32:32+xl]); diff=bz2.decompress(patch[32+xl:32+xl+yl]); extra=bz2.decompress(patch[32+xl+yl:])
    ops=[];oldpos=0;dp=0;ep=0;out=bytearray();nops=0
    def emit(t,*a): ops.append((t,)+a)
    for i in range(0,len(ctrl),24):
        x,y,z=offtin(ctrl[i:i+8]),offtin(ctrl[i+8:i+16]),offtin(ctrl[i+16:i+24])
        d=diff[dp:dp+x]; dp+=x
        j=0
        for m in re.finditer(rb'\x00{24,}',d):
            if m.start()>j: emit('D',oldpos+j,d[j:m.start()])
            emit('C',oldpos+m.start(),m.end()-m.start()); j=m.end()
        if j<x: emit('D',oldpos+j,d[j:x])
        oldpos+=x
        if y: emit('I',extra[ep:ep+y]); ep+=y
        oldpos+=z
    return ops,newsize
def enc_ops(ops):
    b=bytearray(struct.pack('<I',len(ops)))
    for o in ops:
        t=o[0]
        if t=='C':
            for s in range(0,o[2],1<<30): pass
            b+=b'C'+struct.pack('<QI',o[1],o[2])
        elif t=='D': b+=b'D'+struct.pack('<QI',o[1],len(o[2]))+bytes(o[2])
        else: b+=b'I'+struct.pack('<I',len(o[1]))+bytes(o[1])
    return bytes(b)
def delta(old,new,cache=None):
    if cache and os.path.exists(cache): p=open(cache,'rb').read()
    else: p=bsdiff4.diff(old,new)
    ops,ns=to_ops(p); assert ns==len(new)
    return enc_ops(ops)
def rd(p): return open(p,'rb').read()
def cs(s): b=s.encode(); return struct.pack('<I',len(b))+b
U="/mnt/user-data/uploads/Am I Nima/Am I Nima_Data/"
A=U+"StreamingAssets/aa/"; S=A+"StandaloneWindows64/"
O="outB/fichiers/Am I Nima_Data/StreamingAssets/aa/"
files=[]
# data.unity3d
import io
odcrc=0;odn=0
with open(U+'data.unity3d','rb') as fh:
    while True:
        c=fh.read(1<<24)
        if not c: break
        odcrc=zlib.crc32(c,odcrc);odn+=len(c)
nodes=[('sharedassets2.assets','sa2.assets','sa2_new.assets'),('level1','n_level1','level1_new.assets'),('level2','n_level2','level2_new.assets'),('resources.assets','n_resources_assets','resources_new.assets')]
body=struct.pack('<I',len(nodes))
nd=b''
for nm,o,n in nodes:
    no,nn=rd(o),rd(n)
    nd+=cs(nm)+struct.pack('<IQ',zlib.crc32(nn),len(nn))+delta(no,nn,'pkg/%s.bsd'%o)
files.append(('data.unity3d',2,None,None,struct.pack('<I',len(nodes))+nd))
def plain(rel,oldp,newp):
    o,n=rd(oldp),rd(newp); files.append((rel,1,o,n,delta(o,n)))
plain('StreamingAssets/aa/catalog.json',A+'catalog.json.backup_vf',O+'catalog.json')
plain('StreamingAssets/aa/StandaloneWindows64/localization-string-tables-english(en)_assets_all.bundle',S+'localization-string-tables-english(en)_assets_all.bundle.backup_vf',O+'StandaloneWindows64/localization-string-tables-english(en)_assets_all.bundle')
plain('StreamingAssets/aa/StandaloneWindows64/localization-assets-shared_assets_all.bundle',S+'localization-assets-shared_assets_all.bundle',O+'StandaloneWindows64/localization-assets-shared_assets_all.bundle')
out=bytearray(b'NVFP0001'+struct.pack('<I',len(files)))
for f in files: out+=cs(f[0])
for rel,kind,o,n,dl in files:
    if o is None: out+=struct.pack('<BIQIQ',kind,odcrc,odn,0,0)+dl
    else: out+=struct.pack('<BIQIQ',kind,zlib.crc32(o),len(o),zlib.crc32(n),len(n))+dl
    print(rel,len(dl))
# data.unity3d : le nouveau crc (ncrc) n'est pas verifiable (fichier reconstruit autrement) -> ignore cote C
open('pkg/vf.patch','wb').write(out); print('patch',len(out))
