"""Мита WITS/TRAINS: MFN для всіх країн, преференція для України, де про неї звітують."""
import urllib.request,json,os,re,sys,time
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__));C=os.path.join(D,"cache_t");os.makedirs(C,exist_ok=True)
H="040900 151219 080232 081190 180690 190531 190219 200979 110100 940360 330499 610910".split()
s=open(sys.argv[1],encoding="utf-8-sig").read();d={}
for b in re.findall(r'<wits:reporter .*?</wits:reporter>',s,re.S):
    c=re.search(r'countrycode="(\d+)" iso3Code="(\w*)" isgroup="(\w+)"',b);y=int(re.search(r'<wits:year>(\d+)',b)[1]);p=re.search(r'<wits:partnerlist>(.*?)<',b)
    if c: d.setdefault(c[1],{})[y]=(c[2],bool(p) and '804;' in p[1])
R=[k for k,v in d.items() if max(v)>=2015]
import subprocess
def q(a):
    rs,part,y=a;f=os.path.join(C,f"{part}_{y}_{rs[0]}_{len(rs)}.json")
    if os.path.exists(f): return
    u=f"https://wits.worldbank.org/API/V1/SDMX/V21/datasource/TRN/reporter/{';'.join(rs)}/partner/{part}/product/{';'.join(H)}/year/{y}/datatype/reported?format=JSON"
    for i in range(2):
        r=subprocess.run(["curl","-s","-g","-m","150","-w","\n%{http_code}",u],capture_output=True,text=True,encoding="utf8");b,_,c=r.stdout.rpartition("\n")
        if c=="200": open(f,"w",encoding="utf8").write(b); print("ok",part,y,rs[0],len(b),flush=True); return
        print("err",part,y,rs[0],c,flush=True)
        if c in("404","403"): return
        time.sleep(5)
def got():
    g=set()
    for f in os.listdir(C):
        if f.startswith("000"): g|={v["id"] for v in next(x for x in json.loads(open(os.path.join(C,f),encoding="utf8").read().replace(":[,",":[null,"))["structure"]["dimensions"]["series"] if x["id"]=="REPORTER")["values"]}
    return g
def run(J):
    print("jobs",len(J),flush=True)
    with ThreadPoolExecutor(3) as ex: list(ex.map(q,J))
run([([k],"804",max(d[k])) for k in R if d[k][max(d[k])][1]]+[(R[i:i+6],"000",2022) for i in range(0,len(R),6)])
by={}
for k in R:
    if k not in got(): by.setdefault(max(d[k]),[]).append(k)
run([(l[i:i+6],"000",y) for y,l in by.items() for i in range(0,len(l),6)])
print("DONE",len(got()),"of",len(R))
