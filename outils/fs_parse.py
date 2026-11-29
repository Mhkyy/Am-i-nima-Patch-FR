import struct, lz4.block, sys
P='/mnt/user-data/uploads/Am I Nima/Am I Nima_Data/data.unity3d'
f=open(P,'rb')
def cstr():
    b=b''
    while True:
        c=f.read(1)
        if c==b'\0':return b
        b+=c
print(cstr()); print(struct.unpack('>I',f.read(4))); print(cstr(),cstr())
size,cbi,ubi,flags=struct.unpack('>qIII',f.read(20))
print(size,cbi,ubi,hex(flags))
if flags&0x80: f.seek(size-cbi)
else:
    pos=f.tell()
    if flags&0x200: f.seek((pos+15)//16*16)
bi=f.read(cbi)
comp=flags&0x3f
print('comp',comp)
bi=lz4.block.decompress(bi,uncompressed_size=ubi) if comp in(2,3) else bi
hash16=bi[:16]; n=struct.unpack('>I',bi[16:20])[0]
blocks=[struct.unpack('>IIH',bi[20+i*10:30+i*10]) for i in range(n)]
off=20+n*10
m=struct.unpack('>I',bi[off:off+4])[0]; off+=4
nodes=[]
for i in range(m):
    o,s,fl=struct.unpack('>qqI',bi[off:off+20]); off+=20
    e=bi.index(b'\0',off); nm=bi[off:e].decode(); off=e+1
    nodes.append((o,s,fl,nm))
print(n,'blocks',sum(b[0] for b in blocks),sum(b[1] for b in blocks)); 
for x in nodes: print(x)
print(set(b[2] for b in blocks))
