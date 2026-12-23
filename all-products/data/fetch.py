"""Збирає дані UN Comtrade (публічний preview API) і World Bank у data/cache."""
import urllib.request,json,time,os,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))
B="https://comtradeapi.un.org/public/v1/preview/C/A/HS?customsCode=C00&motCode=0&partner2Code=0&flowCode=M"
PRODUCTS="0409 151219 080232 0811 1806 1905 1902 200979 1101 940360 330499 6109".split()
MARKETS=[276,616,251,380,724,528,203,642,348,703,440,40,56,752,208,826,757,579,842,124,392,410,156,784,682,792,818,376,398,498,268]
def get(url):
    p=os.path.join(D,"cache",hashlib.md5(url.encode()).hexdigest()+".json")
    if os.path.exists(p): return json.load(open(p,encoding="utf8"))
    for i in range(6):
        try:
            d=json.load(urllib.request.urlopen(url,timeout=60)); json.dump(d,open(p,"w",encoding="utf8")); return d
        except Exception as e: err=e; time.sleep(2+3*i)
    print("FAIL",err,url[-120:],flush=True)
def ct(reps,year,cmds,partners=None):
    u=B+f"&reporterCode={','.join(map(str,reps))}&period={year}&cmdCode={','.join(cmds)}"
    if partners: u+=f"&partnerCode={partners}"
    d=get(u)
    if d is None: return []
    r=d.get("data") or []
    if len(r)>=500:
        if len(reps)>1: h=len(reps)//2; return ct(reps[:h],year,cmds,partners)+ct(reps[h:],year,cmds,partners)
        h=len(cmds)//2
        if h: return ct(reps,year,cmds[:h],partners)+ct(reps,year,cmds[h:],partners)
        print("TRUNCATED",reps,cmds)
    return r
def ch(l,n): return [l[i:i+n] for i in range(0,len(l),n)]
trend=[(r,y,PRODUCTS,"0,804") for y in range(2019,2026) for r in ch(MARKETS,16)]
part=[(r,2024,[c],None) for c in PRODUCTS for r in ch(MARKETS,6)]
wb=["GOV_WGI_RL.EST","LP.LPI.OVRL.XQ","NY.GDP.PCAP.PP.CD"]
if __name__=="__main__":
    t=time.time()
    with ThreadPoolExecutor(4) as ex:
        a=[r for x in ex.map(lambda q:ct(*q),trend) for r in x]
        b=[r for x in ex.map(lambda q:ct(*q),part) for r in x]
    keep=lambda r:{k:r[k] for k in("reporterCode","period","partnerCode","cmdCode","primaryValue","netWgt","qty","qtyUnitCode","isNetWgtEstimated")}
    json.dump({"trend":[keep(r) for r in a],"part":[keep(r) for r in b]},open(os.path.join(D,"raw.json"),"w"))
    print(len(a),len(b),round(time.time()-t))
