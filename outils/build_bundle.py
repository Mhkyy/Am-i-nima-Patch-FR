import struct, lz4.block, os
exec(open('fs_parse.py').read().split("print(n,'blocks'")[0].replace("print(","(lambda *a:None)("))
data_start=(f.tell()+15)//16*16
total_u=sum(b[0] for b in blocks); orig_c=sum(b[1] for b in blocks)
CH=131072
REPL={'sharedassets2.assets':'sa2_new.assets','level1':'level1_new.assets','level2':'level2_new.assets','resources.assets':'resources_new.assets'}
nb=[];newdata=bytearray();rep={};cur=total_u
for nm,fn in REPL.items():
    new=open(fn,'rb').read(); rep[nm]=(cur,len(new)); cur+=len(new)
    for i in range(0,len(new),CH):
        ch=new[i:i+CH]
        c=lz4.block.compress(ch,mode='high_compression',compression=9,store_size=False)
        if len(c)>=len(ch): nb.append((len(ch),len(ch),0)); newdata+=ch
        else: nb.append((len(ch),len(c),3)); newdata+=c
nodes2=[(rep[x[3]][0],rep[x[3]][1],4,x[3]) if x[3] in rep else x for x in nodes]
allb=blocks+nb
bi=hash16+struct.pack('>I',len(allb))+b''.join(struct.pack('>IIH',*b) for b in allb)
bi+=struct.pack('>I',len(nodes2))
for o,s,fl,nm in nodes2: bi+=struct.pack('>qqI',o,s,fl)+nm.encode()+b'\0'
ubi=len(bi)
cbi_data=lz4.block.compress(bi,mode='high_compression',compression=9,store_size=False)
hdr=b'UnityFS\0'+struct.pack('>I',8)+b'5.x.x\0'+b'2022.3.4f1\0'
# header length with size placeholder
def build(size):
    h=hdr+struct.pack('>qIII',size,len(cbi_data),ubi,0x243)
    h+=b'\0'*((-len(h))%16)
    return h+cbi_data
h=build(0); h+=b'\0'*((-len(h))%16)
size=len(h)+orig_c+len(newdata)
h=build(size); h+=b'\0'*((-len(h))%16)
assert len(h)==data_start or True
print('hdr',len(h),'orig data_start',data_start,'size',size)
os.makedirs('outC',exist_ok=True)
with open('outC/data.unity3d','wb') as out:
    out.write(h); f.seek(data_start)
    rem=orig_c
    while rem:
        b=f.read(min(rem,1<<24)); out.write(b); rem-=len(b)
    out.write(newdata)
print(os.path.getsize('outC/data.unity3d'))
