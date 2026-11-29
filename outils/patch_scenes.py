import UnityPy,pickle
ui=pickle.load(open('ui_raw.pkl','rb'))
for fn,out in (('level1','level1_new.assets'),('level2','level2_new.assets')):
    env=UnityPy.load('n_'+fn); sf=list(env.files.values())[0]
    for pid,raw in ui[fn].items(): sf.objects[pid].set_raw_data(raw)
    d=sf.save(); open(out,'wb').write(d); print(fn,len(d))
