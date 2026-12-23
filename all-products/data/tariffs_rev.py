"""WITS: усі коди HS6 за один запит на країну. Останній рік до 2022, інакше останній наявний."""
import json,os,re,time,subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs("cache/t",exist_ok=True)
s=open("../../data/law/avail.xml",encoding="utf-8-sig").read();d={}
for b in re.findall(r'<wits:reporter .*?</wits:reporter>',s,re.S):
    c=re.search(r'countrycode="(\d+)" iso3Code="(\w*)"',b);y=int(re.search(r'<wits:year>(\d+)',b)[1]);p=re.search(r'<wits:partnerlist>(.*?)<',b)
    if c: d.setdefault(c[1],{})[y]=bool(p) and '804;' in p[1]
R=[k for k in d if max(d[k])>=2015]
first="918 840 826 124 156 356 792 392 410 818 682 784 376 498 756 578 360 704 764 458 702 036 076 484 710 566 012 504 788 368 400 422".split()
R.sort(key=lambda k:first.index(k) if k in first else 99)
J=[(k,"000",max(d[k])) for k in R]+[(k,"804",max(y for y in d[k] if d[k][y])) for k in R if any(d[k].values()) and max(y for y in d[k] if d[k][y])>=2015]
J.sort(key=lambda j:(j[1]!="804",))
def q(j):
    k,p,y=j;f=f"cache/t/{p}_{k}_{y}.json"
    if os.path.exists(f): return
    u=f"https://wits.worldbank.org/API/V1/SDMX/V21/datasource/TRN/reporter/{k}/partner/{p}/product/all/year/{y}/datatype/reported?format=JSON"
    for i in range(3):
        r=subprocess.run(["curl","-s","-g","-m","280","-o",f+".tm2","-w","%{http_code}",u],capture_output=True,text=True);c=r.stdout.strip()
        if c=="200":
            try: json.loads(open(f+".tm2",encoding="utf8").read().replace(":[,",":[null,"))
            except Exception: c="badjson"
            else: os.replace(f+".tm2",f);print("ok",*j,flush=True);return
        print("err",*j,c,flush=True)
        if c=="403": time.sleep(300)
        elif c=="404": return
        else: time.sleep(10)
J.reverse()
print("jobs",len(J),flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(q,J))
print("DONE")
