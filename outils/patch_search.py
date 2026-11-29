import UnityPy, struct, json, re, unicodedata, sys
sys.path.insert(0,'.')
from newkw import NEWKW
g=json.load(open('glossary.json'))
def strip_acc(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
def terms(key,fr):
    out=[]
    for t in (fr,fr.lower(),strip_acc(fr).lower(),key,key.lower()):
        if t and t not in out: out.append(t)
    return out
def u16(s): return s.encode('utf-16-le')
def ent(key,ts,nid,first=False):
    b=b"\x04.'\x01\x02\0\0\0$\0k\0\x01"+struct.pack('<i',len(key))+u16(key)+b"\x01\x01\x02\0\0\0$\0v\0"
    if first: b+=b"/\x03\0\0\0\x01\x19\0\0\0"+u16("System.String[], mscorlib")+struct.pack('<i',nid)
    else: b+=b"0\x03\0\0\0"+struct.pack('<i',nid)
    b+=b"\x06"+struct.pack('<q',len(ts))
    for t in ts: b+=b"(\x01"+struct.pack('<i',len(t))+u16(t)
    return b+b"\x07\x05\x05"
env=UnityPy.load('n_resources_assets'); sf=list(env.files.values())[0]
o=sf.objects[1175]; raw=o.get_raw_data()
L=struct.unpack_from('<i',raw,60)[0]; odin=raw[64:64+L]; tail=raw[64+L:]
first=b"\x04.'\x01\x02\0\0\0$\0k\0\x01\x04\0\0\0"+u16("Nima")+b"\x01\x01\x02\0\0\0$\0v\0/"
s=odin.find(first); assert s>9
assert odin[s-9]==6 and struct.unpack_from('<q',odin,s-8)[0]==369
ja=b"\x04.'\x01\x02\0\0\0$\0k\0\x01\x02\0\0\0j\0a\0"
j=odin.find(ja); assert j>0 and odin[j-3:j]==b"\x07\x05\x05"
e_end=j-3
region=odin[s:e_end]
keys=[m.group(1) for m in re.finditer(rb"\x04\.'\x01\x02\0\0\0\$\0k\0\x01(?:[\x01-\x7f])\0\0\0((?:[^\0]\0)+)",region)]
# lecture des clés dans l'ordre
ks=[]
for m in re.finditer(rb"\x04\.'\x01\x02\0\0\0\$\0k\0\x01",region):
    p=m.end(); n=struct.unpack_from('<i',region,p)[0]; ks.append(region[p+4:p+4+2*n].decode('utf-16-le'))
print(len(ks),ks[:3],ks[-2:])
assert len(ks)==369
new=bytearray(); nid=100000
allk=list(ks)+[k for k in NEWKW if k not in ks]
for i,k in enumerate(allk):
    fr=g.get(k) or g.get(k.capitalize()) or NEWKW.get(k) or k
    if k.isupper() and k.capitalize() in g: fr=g[k.capitalize()]
    new+=ent(k,terms(k,fr),3 if i==0 else nid,first=(i==0)); nid+=1
odin2=odin[:s-8]+struct.pack('<q',len(allk))+bytes(new)+odin[e_end:]
raw2=raw[:60]+struct.pack('<i',len(odin2))+odin2
raw2+=b'\0'*((-len(odin2))%4)+tail[((-L)%4):] if False else b''
# alignement : octets de padding d'origine entre fin du tableau et suite
pad_old=(-L)%4
rest=tail[pad_old:]
raw2=raw[:60]+struct.pack('<i',len(odin2))+odin2+b'\0'*((-len(odin2))%4)+rest
o.set_raw_data(raw2)
open('resources_new.assets','wb').write(sf.save())
print('ok',len(raw),len(raw2),len(allk))
