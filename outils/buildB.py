import UnityPy, json, base64, struct, os, sys
sys.path.insert(0,'.')
from newkw import NEWKW
NEWID0=80000000000000000
U="/mnt/user-data/uploads/Am I Nima/Am I Nima_Data/StreamingAssets/aa/"
OUT="outB/fichiers/Am I Nima_Data/StreamingAssets/aa/"
EN=U+"StandaloneWindows64/localization-string-tables-english(en)_assets_all.bundle"
FR=U+"StandaloneWindows64/localization-string-tables-french(fr)_assets_all.bundle"
BN="localization-string-tables-english(en)_assets_all.bundle"

# 1) textes FR (UI + Keywords) depuis le bundle français v1, indexés par ID
def tables(path):
    env=UnityPy.load(path); d={}
    for o in env.objects:
        if o.type.name=="MonoBehaviour":
            t=o.read_typetree()
            if "m_TableData" in t: d[t["m_Name"].rsplit("_",1)[0]]=t
    return env,d
INK={k:v.replace("œ","oe").replace("Œ","OE") for k,v in json.load(open("ink_fr.json")).items()}
_,frt=tables(FR)
env,ent=tables(EN)
n=0
for o in env.objects:
    if o.type.name!="MonoBehaviour": continue
    t=o.read_typetree()
    if "m_TableData" not in t: continue
    coll=t["m_Name"].rsplit("_",1)[0]
    if coll=="Ink":
        for e in t["m_TableData"]:
            v=INK.get(str(e["m_Id"]))
            assert v is not None, e["m_Id"]
            if coll=="UI" and e["m_Id"]==3238680677302318: v="Écraser ?"
            e["m_Localized"]=v; n+=1
        if coll=="Keywords":
            for i,(k,v) in enumerate(NEWKW.items()):
                t["m_TableData"].append({"m_Id":NEWID0+i,"m_Localized":v,"m_Metadata":{"m_Items":[]}}); n+=1
        o.save_typetree(t); continue
    if coll in("UI","Keywords"):
        fr={e["m_Id"]:e["m_Localized"] for e in frt[coll]["m_TableData"]}
        for e in t["m_TableData"]:
            v=fr[e["m_Id"]]
            if coll=="Keywords" and v=="Inconnu": v="Inconnue"
            if coll=="UI" and v in("Jour :","Temps :","Mots :"): v=v+" "
            if coll=="UI" and e["m_Id"]==3238680677302318: v="Écraser ?"
            e["m_Localized"]=v; n+=1
        if coll=="Keywords":
            for i,(k,v) in enumerate(NEWKW.items()):
                t["m_TableData"].append({"m_Id":NEWID0+i,"m_Localized":v,"m_Metadata":{"m_Items":[]}}); n+=1
        o.save_typetree(t)
print("entrées remplacées:",n)
data=env.file.save(packer="lz4")
open(OUT+"StandaloneWindows64/"+BN,"wb").write(data)
size=len(data); print("bundle:",size)


# 1b) bundle partagé : clés des nouveaux mots
SH=U+"StandaloneWindows64/localization-assets-shared_assets_all.bundle"
SBN="localization-assets-shared_assets_all.bundle"
senv=UnityPy.load(SH)
for o in senv.objects:
    if o.type.name!="MonoBehaviour": continue
    t=o.read_typetree()
    if t.get("m_Name")=="Keywords Shared Data":
        have={e["m_Key"] for e in t["m_Entries"]}
        assert not any(k in have for k in NEWKW), "clé déjà présente"
        for i,k in enumerate(NEWKW): t["m_Entries"].append({"m_Id":NEWID0+i,"m_Key":k,"m_Metadata":{"m_Items":[]}})
        o.save_typetree(t)
sdata=senv.file.save(packer="lz4")
open(OUT+"StandaloneWindows64/"+SBN,"wb").write(sdata); print("bundle partagé:",len(sdata))
# 2) catalogue d'origine : on met CRC=0 et la nouvelle taille pour CE bundle uniquement
c=json.load(open(U+"catalog.json.backup_vf"))
for BN,size in ((BN,size),(SBN,len(sdata))):
  if True:
    ex=bytearray(base64.b64decode(c["m_ExtraDataString"])); ent_b=bytearray(base64.b64decode(c["m_EntryDataString"]))
    ids=c["m_InternalIds"]
    target=[i for i,s in enumerate(ids) if s.endswith(BN)][0]
    ne=struct.unpack_from("<i",ent_b,0)[0]
    for k in range(ne):
        e=struct.unpack_from("<7i",ent_b,4+28*k)
        if e[0]==target: ek=k; break
    e=list(struct.unpack_from("<7i",ent_b,4+28*ek))
    # lire l'ancien JSON
    off=e[4]; assert ex[off]==7
    al=ex[off+1]; a=ex[off+2:off+2+al].decode(); p=off+2+al
    cl=ex[p]; cn=ex[p+1:p+1+cl].decode(); p+=1+cl
    jl=struct.unpack_from("<i",ex,p)[0]; js=ex[p+4:p+4+jl].decode("utf-16-le")
    j=json.loads(js); print("ancien:",{k:j[k] for k in("m_Hash","m_Crc","m_BundleSize")})
    j["m_Crc"]=0; j["m_BundleSize"]=size
    newjs=json.dumps(j,separators=(",",":")).encode("utf-16-le")
    new=bytes([7,len(a.encode())])+a.encode()+bytes([len(cn.encode())])+cn.encode()+struct.pack("<i",len(newjs))+newjs
    newoff=len(ex); ex.extend(new)
    e[4]=newoff
    struct.pack_into("<7i",ent_b,4+28*ek,*e)
    c["m_ExtraDataString"]=base64.b64encode(bytes(ex)).decode()
    c["m_EntryDataString"]=base64.b64encode(bytes(ent_b)).decode()
json.dump(c,open(OUT+"catalog.json","w",encoding="utf-8",newline=""),separators=(",",":"),ensure_ascii=False)
print("catalog:",os.path.getsize(OUT+"catalog.json"),"(origine 48198) | entrée",ek,ids[target][-60:])
