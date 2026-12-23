"""Форми сертифікатів, погоджені Держпродспоживслужбою (law/n/dp.json) -> certs.json {країна:{HS4:[назви груп,рік]}}. Беруться лише однозначні назви."""
import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));D=json.load(open("law/n/dp.json",encoding="utf8"))
I={"Азербайджан":"AZ","Албанія":"AL","Алжир":"DZ","Ангола":"AO","Аргентина":"AR","Бахрейн":"BH","Боснія та Герцоговина":"BA","Великобританія":"GB","Декларація":"GB","Соціалістична Республіка В'єтнам":"VN","Гана":"GH","Гонконг":"HK","Грузія":"GE","Домініканська Республіка":"DO","Ефіопія":"ET","Єгипет":"EG","Ізраїль":"IL","Ірак":"IQ","Йорданія":"JO","Канада":"CA","Катар":"QA","Кенія":"KE","Китай":"CN","Республіка Корея":"KR","Кот-д’Івуару":"CI","Кувейт":"KW","Республіка Ліберія":"LR","Республіка Ліван":"LB","Лівія":"LY","Малайзія":"MY","Марокко":"MA","Молдова":"MD","ОАЕ":"AE","Оман":"OM","ПАР":"ZA","Північна Македонія":"MK","Саудівська Аравія":"SA","Сербія":"RS","Сінгапур":"SG","Республіка Таджикистан":"TJ","Туніс":"TN","Туреччина":"TR","Туркменістан":"TM","Республіка Узбекистан":"UZ","Республіка Чилі":"CL","Чорногорія":"ME","Японія":"JP","Євразійський економічний союз, ЄАЕС":"KZ AM KG"}
MILK="0401 0402 0403 0404 0405 0406".split();FISH="0302 0303 0304 0305 1604".split()
def kinds(t):
    s=t.lower().replace("’","'").replace("ʼ","'");r=[]
    if re.search(r"перелік|декларац|пояснення|інструкц|транзиту, 20|прямого транзиту|композитн|підприємств|потужност|доданого|інспектор",s): return r
    pf=re.search(r"домашніх тварин|котів та собак",s);feed=re.search(r"корм|борошн|білк|протеїн|жувальн",s);nf=re.search(r"не призначен|годівлі|замінник",s)
    if pf and re.search(r"корм",s) and not re.search(r"сирих|перевезення|переміщення|нехарчов",s): r.append(("корми для домашніх тварин",["2309"]))
    if feed or nf or pf: return r
    if re.search(r"моло(ка|чн|ко)",s) and not re.search(r"молодняк|маточного",s): r.append(("молочні продукти",MILK))
    if re.search(r"яєчн|яєчний",s): r.append(("яєчні продукти",["0408"]))
    if re.search(r"(столов\w*|товарних|свіжих|курячих)\s+я[єй]ц|експорт\w* яєць|імпорту яєць|ввезення[^,]*яєць|м.яса птиці та продуктів з нього, яєць",s) and not re.search(r"інкуб",s): r.append(("столові яйця",["0407"]))
    live=re.search(r"забою|забійн|племінн|відгодівл|живої|живих|живі|молодняк|сперм|ембріон|розведення|інкуб|користувальн",s) and not re.search(r"процесі забою|від забитої",s)
    if live:
        if re.search(r"велик\w* рогат\w* худоб|врх",s) and not re.search(r"сперм|ембріон",s): r.append(("жива велика рогата худоба",["0102"]))
        if re.search(r"овець|вівц|баранів|кіз",s) and not re.search(r"сперм",s): r.append(("живі вівці та кози",["0104"]))
        if re.search(r"равлик",s): r.append(("равлики",["0307"]))
        return r
    meat=re.search(r"м.?ясо|м.?яса|мясо|мяса|яловичин",s)
    if meat and re.search(r"птиц|птах",s) and not re.search(r"окрім птиці",s): r.append(("м'ясо птиці",["0207"]))
    if meat and re.search(r"яловичин|врх|велик\w* рогат",s): r.append(("яловичина",["0202"] if re.search(r"заморож",s) and not re.search(r"охолодж|свіж",s) else ["0201","0202"]))
    if re.search(r"м'яса овець|баранин|м.яса овець",s): r.append(("баранина",["0204"]))
    if re.search(r"ковбас|м'ясн\w* (вироб|продукт)|м.ясних (виробів|продуктів)|м'ясні (вироби|продукти)",s) and not re.search(r"напівфабр",s): r.append(("м'ясні вироби",["1601","1602"]))
    if re.search(r"рибу|риби|рибн|рибопрод|водних (продукт|твар)|водні",s) and not re.search(r"декоратив|прісноводн\w* рибою|аквакультур",s): r.append(("риба й рибні продукти",FISH))
    if re.search(r"\bмед\b|\bмеду\b",s) and not re.search(r"медоносн",s): r.append(("мед",["0409"]))
    if re.search(r"желатин|колаген",s): r.append(("желатин або колаген",["3503"]))
    if re.search(r"кишков\w* оболон",s): r.append(("кишкові оболонки",["0504"]))
    if re.search(r"равлик",s): r.append(("равлики",["0307"]))
    return r
O={}
for c,l in D.items():
    if c not in I: continue
    for t in l:
        y=re.findall(r"20[12]\d",t);y=max(y) if y else ""
        for i in I[c].split():
            j="TW" if "Тайван" in t else i
            for n,cs in kinds(t):
                for h in cs:
                    e=O.setdefault(j,{}).setdefault(h,[[],""]);n in e[0] or e[0].append(n);e[1]=max(e[1],y)
if __name__=="__main__":
    json.dump(O,open("certs.json","w",encoding="utf8"),ensure_ascii=False,separators=(",",":"));print(len(O),sum(map(len,O.values())))
    for j,d in sorted(O.items()):
        g={}
        for h,(n,y) in d.items(): g.setdefault((", ".join(n),y),[]).append(h)
        print(j,"; ".join(f"{'/'.join(v)} {k[0]} {k[1]}" for k,v in g.items()))
