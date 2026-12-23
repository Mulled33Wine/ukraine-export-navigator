import json,glob,os,collections
t=collections.defaultdict(set);p=collections.defaultdict(set);o=[]
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cache","*.json")):
    d=json.load(open(f,encoding="utf8"))
    if not(isinstance(d,dict) and "data" in d): o.append((os.path.basename(f),os.path.getsize(f)));continue
    r=d["data"] or []; ps={x["partnerCode"] for x in r}
    if ps<={0,804}: 
        for x in r: t[x["period"]].add((x["reporterCode"],x["cmdCode"]))
        print("trend file",len(r),{x["period"] for x in r},len({x["reporterCode"] for x in r}))
    else:
        for x in r: p[x["cmdCode"]].add(x["reporterCode"])
        print("part file",len(r),{x["cmdCode"] for x in r},len({x["reporterCode"] for x in r}))
for k in sorted(t): print(k,len(t[k]),len({a for a,_ in t[k]}))
for k in p: print(k,len(p[k]))
print(o)
