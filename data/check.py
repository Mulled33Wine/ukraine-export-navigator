"""Незалежний перерахунок кількох випадків (не використовує код сторінки)."""
import json,os,math,statistics as st
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"dataset2.json")))
def one(h,i,cost,pay,floor,road):
    e=D["d"][h][i];k=D["m"][i]["k"]
    ua=[v/x for v,x in zip(e["u"],e["x"]) if v>0 and x>=20][-3:];p=st.median(ua)
    d=k*(1.3 if road else 1.6);d=d if road else max(2500,d)
    lo,hi=((150+1.3*d,600+2.6*d) if road else (1600+.12*d,4700+.38*d));log=(lo+hi)/2/pay/1000
    sell=max(p,floor or 0);return i,h,round(p,4),round(sell,4),round(log,4),round((sell-log-cost)/sell,4)
print(one("0409","DE",1.6,20,2.713,True));print(one("0409","CA",1.6,20,3.285,False));print(one("151219","CH",1.05,22,.61,True))
