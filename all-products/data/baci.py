"""BACI (CEPII, HS17, V202601) -> HS4: імпорт країн, частка України, конкуренти. v: тис. $, q: т."""
import sys,json,subprocess,collections,time
S=sys.argv[1];y=int(sys.argv[2]);t0=time.time()
p=subprocess.Popen(["unzip","-p",S+"/b17.zip",f"BACI_HS17_Y{y}_V202601.csv"],stdout=subprocess.PIPE,bufsize=1<<22)
T=collections.defaultdict(lambda:[0.,0.,0.,0.,0.,0.]) # v, v з вагою, q, UA v, UA v з вагою, UA q
C=collections.defaultdict(lambda:[0.,0.,0.]);H=collections.defaultdict(lambda:[0.,0.])
next(p.stdout)
for l in p.stdout:
    _,i,j,k,v,q=l.split(b",");v=float(v);q=q.strip();w=0. if q in(b"NA",b"") else float(q)
    a=T[k[:4]+j];a[0]+=v
    if w: a[1]+=v;a[2]+=w
    if i==b"804":
        a[3]+=v;h=H[k+j];h[0]+=v
        if w: a[4]+=v;a[5]+=w;h[1]+=w
    if y==2024:
        c=C[k[:4]+j+b"_"+i];c[0]+=v
        if w: c[1]+=v;c[2]+=w
o={"T":{k.decode():[round(x,2) for x in v] for k,v in T.items()},"H":{k.decode():[round(x,2) for x in v] for k,v in H.items()}}
if y==2024:
    g=collections.defaultdict(list)
    for k,c in C.items():
        a,i=k.decode().split("_");g[a].append([int(i),round(c[0]),round(c[1]/c[2],3) if c[2] else 0])
    o["C"]={a:[round(sum((x[1]/s)**2 for x in l),3) if (s:=sum(x[1] for x in l)) else 0,sorted(l,key=lambda x:-x[1])[:7]] for a,l in g.items()}
json.dump(o,open(f"cache/baci_{y}.json","w"));print(y,len(T),round(time.time()-t0),"s",flush=True)
