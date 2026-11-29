import struct, lz4.block
exec(open('fs_parse.py').read().split("print(n,'blocks'")[0].replace("print(","(lambda *a:None)("))
data_start=(f.tell()+15)//16*16
NODE=[x for x in nodes if x[3]=='sharedassets2.assets'][0]
o,s=NODE[0],NODE[1]
# find blocks
pos=0;cpos=data_start;out=bytearray()
for (us,cs,fl) in blocks:
    if pos+us>o and pos<o+s:
        f.seek(cpos);raw=f.read(cs)
        d=lz4.block.decompress(raw,uncompressed_size=us) if fl&0x3f in (2,3) else raw
        a=max(o-pos,0);b=min(o+s-pos,us)
        out+=d[a:b]
    pos+=us;cpos+=cs
assert len(out)==s
open('sa2.assets','wb').write(out)
print('ok',len(out),data_start)
