import UnityPy, struct, sys, pickle, re, json
sys.path.insert(0,'.')
from ui_map import *
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
ROOT="/mnt/user-data/uploads/Am I Nima/Am I Nima_Data/"
env=UnityPy.load(ROOT+"data.unity3d"); F=env.file.files
ggm=F["globalgamemanagers.assets"]
names={pid:o.read().m_ClassName for pid,o in ggm.objects.items() if o.type.name=="MonoScript"}
gen=TypeTreeGenerator(ggm.unity_version); gen.load_local_game("/mnt/user-data/uploads/Am I Nima"); env.typetree_generator=gen
out={}; log=[]
def tr_text(t,size):
    if t in T: return T[t]
    if t=="Load": return "Charger"
    if t=="Save": return SAVE_BIG if (size or 0)>40 else SAVE_SMALL
    lines=t.replace('\r\n','\n').split('\n')
    nz=[l for l in lines if l.strip()]
    if nz and len(nz)>=1 and all(l.strip() in ROLES for l in nz) and len(t)>12:
        sep='\r\n' if '\r\n' in t else '\n'
        return sep.join(ROLES.get(l.strip(),l) if l.strip() else l for l in t.split(sep))
    return None
def qol(t,size):
    size=size or 0
    if t=='Day 1' and size==40: return (14,32,0)
    if t in('Autosave','Last Save') and size==17: return (9,16,0)
    if t in('Autosaves','Manual Saves') and size==36: return (16,30,0)
    if t=='See All Autosaves >>': return (12,24,0)
    if size==32 and t in('Main Menu','Cancel','Quit','Go back to main menu?','Quit without saving?'): return (14,32,0)
    if size==20 and t in('Unsaved progress will be lost.','last autosave: '): return (11,19,0)
    if t=='Load Last Autosave' or t=='Back To Main Menu': return (9,16,1)
    return None
for fn in ['level1','level2','sharedassets2.assets']:
    f=F[fn]; ext=[e.path.split("/")[-1] for e in f.externals]
    gi=(ext.index("globalgamemanagers.assets")+1) if "globalgamemanagers.assets" in ext else None
    res=out.setdefault(fn,{})
    for pid,o in f.objects.items():
        if o.type.name!="MonoBehaviour": continue
        raw=o.get_raw_data()
        if len(raw)<28: continue
        sfid,spid=struct.unpack_from("<iq",raw,16)
        c=names.get(spid) if sfid==gi else None
        if fn.startswith('sharedassets2') and pid in (5032,5033,5038):
            t=o.read_typetree()
            t['m_FallbackFontAssetTable']=[{'m_FileID':ext.index('resources.assets')+1,'m_PathID':1180}]
            res[pid]=o.save_typetree(t); log.append((fn,pid,'font fallback')); continue
        if c in("TextMeshProUGUI","TextMeshPro"):
            t=o.read_typetree(); old=t['m_text']; new=tr_text(old,t.get('m_fontSize'))
            q=qol(old,t.get('m_fontSize'))
            if q:
                mn,mx,wrap=q; t['m_enableAutoSizing']=1; t['m_fontSizeMin']=mn; t['m_fontSizeMax']=mx; t['m_fontSize']=mx; t['m_enableWordWrapping']=wrap
            if (new is not None and new!=old) or q:
                if new is not None: t['m_text']=new
                res[pid]=o.save_typetree(t); log.append((fn,pid,old[:40],(new or '')[:40],bool(q)))
        elif c=="TMP_Dropdown":
            t=o.read_typetree(); ch=False
            opts=t['m_Options']['m_Options']
            # ne pas toucher au filtre de mots (logique du jeu : 'All','Mental',...)
            if any(x['m_Text'] in('All','Mental','Life & Death') for x in opts): continue
            if any('Day ' in x['m_Text'] or x['m_Text'] in('English','Japanese') for x in opts): continue
            for x in opts:
                if x['m_Text'] in DROPDOWN: x['m_Text']=DROPDOWN[x['m_Text']]; ch=True
            if ch: res[pid]=o.save_typetree(t); log.append((fn,pid,'dropdown'))
        elif c=="LastSaveUIDisplay":
            t=o.read_typetree()
            if t.get('TextPrefix')=='Last save: ': t['TextPrefix']='Dernière sauvegarde : '; res[pid]=o.save_typetree(t); log.append((fn,pid,'lastsave'))
pickle.dump(out,open('ui_raw.pkl','wb'))
for l in log: print(l)
print({k:len(v) for k,v in out.items()})
