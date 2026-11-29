import json,re,glob,sys
def oe(s): return s.replace('œ','oe').replace('Œ','Oe')
vis=json.load(open('vis.json'))
tr={}
for f in sorted(glob.glob('tr/t*.tsv')):
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        i,_,t=l.partition('\t'); tr[vis[int(i)].strip()]=t.strip()
extra=json.load(open('extra_tr.json')) if len(glob.glob('extra_tr.json')) else {}
tr.update(extra)
j=json.load(open('ink_886_patched.json',encoding='utf-8'))
n=0
def walk(x):
    global n
    if isinstance(x,list):
        for k,e in enumerate(x):
            if isinstance(e,str) and e.startswith('^'):
                t=e[1:]; s=t.strip()
                if s in tr:
                    lead=t[:len(t)-len(t.lstrip())]; trail=t[len(t.rstrip()):]
                    x[k]='^'+lead+oe(tr[s])+trail; n+=1
            else: walk(e)
    elif isinstance(x,dict):
        for v in x.values(): walk(v)
walk(j)
print('replaced nodes',n,'unique translations',len(tr))
s=json.dumps(j,ensure_ascii=False,separators=(',',':'))
open('ink_886_final.json','w',encoding='utf-8').write(s); print(len(s))
