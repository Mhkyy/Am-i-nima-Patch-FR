import bsdiff4,struct,sys,time
pairs=[('sharedassets2.assets','sa2.assets','sa2_new.assets'),('level1','n_level1','level1_new.assets'),('level2','n_level2','level2_new.assets'),('resources.assets','n_resources_assets','resources_new.assets')]
nm=sys.argv[1]
for name,o,n in pairs:
    if name!=nm: continue
    old=open(o,'rb').read(); new=open(n,'rb').read(); t=time.time()
    p=bsdiff4.diff(old,new)
    open('pkg/%s.bsd'%o,'wb').write(p); print(name,len(old),len(new),len(p),time.time()-t)
