import UnityPy, json, pickle, re, struct
env=UnityPy.load('sa2.assets')
sf=list(env.files.values())[0]
o=sf.objects[886]; d=o.read()
print(d.m_Name,len(d.m_Script))
d.m_Script=open('ink_886_final.json',encoding='utf-8').read()
d.save()
# --- polices / textes de scène (sharedassets2)
ui=pickle.load(open('ui_raw.pkl','rb'))['sharedassets2.assets']
for pid,raw in ui.items(): sf.objects[pid].set_raw_data(raw)
# --- Dialogue Database (Yes/No + textes d'exploration)
vis=json.load(open('vis.json')); tr={int(k):v for k,v in json.load(open('tr_all.json')).items()}
vmap={}
for i,v in enumerate(vis): vmap.setdefault(v.strip(),i)
MENU={'Yes':'Oui','No':'Non','Hide':'Cacher','This is my special jar of wishes.':'Voici mon bocal à vœux spécial.','This water has been sitting out here for a while...':'Cette eau traîne ici depuis un moment...'}
raw=sf.objects[5031].get_raw_data()
def enc(s):
    b=s.encode('utf-8'); return struct.pack('<i',len(b))+b+b'\0'*((-len(b))%4)
def fix(raw,fieldname,mapper):
    key=struct.pack('<i',len(fieldname))+fieldname.encode()
    key+=b'\0'*((-len(fieldname))%4)
    out=bytearray(); pos=0; n=0
    for m in re.finditer(re.escape(key),raw):
        if m.start()<pos or m.start()%4: continue
        p=m.end(); L=struct.unpack_from('<i',raw,p)[0]
        if not(0<=L<2000): continue
        s=raw[p+4:p+4+L].decode('utf-8','replace'); new=mapper(s)
        end=p+4+L+((-L)%4)
        if new is None or new==s: continue
        out+=raw[pos:p]; out+=enc(new); pos=end; n+=1
    out+=raw[pos:]; return bytes(out),n
def mmenu(s): return MENU.get(s.strip())
def mdlg(s):
    st=s.strip()
    i=vmap.get(st)
    if i is None or i not in tr: return None
    fr=tr[i]
    lead=s[:len(s)-len(s.lstrip())]; trail=s[len(s.rstrip()):]
    return lead+fr.strip()+trail
raw,n1=fix(raw,'Menu Text',mmenu)
raw,n2=fix(raw,'Dialogue Text',mdlg)
print('DB menu',n1,'dialogue',n2)
sf.objects[5031].set_raw_data(raw)
data=sf.save()
open('sa2_new.assets','wb').write(data)
print(len(data))
