import re
P='../index.html';O='../../index.html';s=open(O,encoding='utf8').read()
def R(a,b,c=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b) if c==0 else s.replace(a,b,c)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
ATK=s[s.index('<p><b>Режим атак.</b>'):];ATK=ATK[:ATK.index('</p>')].replace('Черги фур восени','Для суховантажів через Дунай доплата $78/т є оцінкою: приблизно на стільки (з 11 до 7,5 грн/кг) упала ціна пшениці в порту, про яку там само розповіла фермерка. Судна на Дунаї чекали в середині грудня <a href="https://commodity-board.com/corn-prices-steady-in-black-sea-as-danube-vessel-queues-lengthen">30–45 днів</a>, узято 30. Черги фур восени')+'</p>'
R('<title>Ukraine Export Navigator</title>','<title>Ukraine Export Navigator: усі товари</title>')
cut('<meta name="claude:search"','<meta name="viewport"','<meta name="claude:search" content="Ukraine Export Navigator, all products: an export market selection tool in Ukrainian. A window with suggestions opens first: search 972 four-digit HS product groups exported from Ukraine by name, code or category, see export bans, licences, duties and minimum prices with sources, then rank up to 220 markets by demand, tariff, VAT, EU quota, delivery cost and margin. White page with deep teal input panel, bar charts and a full product status table. Also: UKTZED export status, landed cost calculator.">\n')
R('</style>','''.st{display:inline-block;padding:2px 8px;border:1px solid currentColor;border-radius:4px;font-size:13px;font-weight:500;white-space:nowrap}.st.ban,.st.no{color:var(--acc)}.st.ok,.st.part,.st.res{color:var(--teal)}.st.nv{color:var(--mut)}
#rank small{display:block;font-size:13px;font-weight:400}#rank button{padding-block:6px}
.src{font-size:13px;color:var(--mut)}#all td:nth-child(2),#all th:nth-child(2){text-align:left}#all td button{border:0;padding:0;text-align:left;font-weight:400;line-height:1.3}
.fl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 16px;max-width:820px}@media(max-width:620px){.fl{grid-template-columns:minmax(0,1fr)}#all th:nth-child(3),#all td:nth-child(3){display:none}#all .st{white-space:normal;text-align:left}#all th,#all td{padding-inline:4px}}
</style>''')
R('min="0.01" step="0.01" inputmode="decimal"></label>\n<label>Потужність','min="0.0001" step="any" inputmode="decimal"></label>\n<label>Потужність')
R('min="1" step="1" inputmode="numeric"></label>\n<label>Бюджет','min="0.001" step="any" inputmode="decimal"></label>\n<label>Бюджет')
R('<label>Орієнтир ціни<select','<label>Вантаж у фурі чи контейнері, т<input id="load" type="number" min="0.05" max="30" step="any" inputmode="decimal"></label>\n<label>Орієнтир ціни<select')
R('<section class="band det"><h2 id="mname">','''<section class="band"><h2 id="pname"></h2><p id="pst" style="margin-top:14px"></p><div class="g"><div><h3>Правила вивезення з України</h3><div id="prul"></div></div><div><h3>Що входить до групи</h3><p class="mut" id="pexp"></p><div id="ph6"></div></div></div></section>
<section class="band det"><h2 id="mname">''')
R('<label>Воєнне страхування вантажу, %','<label>Доплата за суховантаж через Дунай, $/т<input id="wb" type="number" min="0" max="1000" step="1" inputmode="decimal"></label>\n<label>Затримка на Дунаї, днів<input id="wz" type="number" min="0" max="180" step="1" inputmode="numeric"></label>\n<label>Воєнне страхування вантажу, %')
R("wc:2600,wi:1}","wc:2600,wb:78,wz:30,wi:1}")
R('data-s="adm"','data-s="quota"')
cut('<li id="s-trade">','<li id="s-duty">','<li id="s-trade"><b>Торгівля, ціни, частки країн.</b> <a href="https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37">BACI, CEPII</a>, 2019–2024; експорт України та шість нових груп: <a href="https://comtradeplus.un.org/">UN Comtrade</a>.</li>\n')
cut('<li id="s-duty">','<li id="s-vat">','<li id="s-duty"><b>Мито.</b> <a href="https://wits.worldbank.org/">WITS / UNCTAD TRAINS</a>, рік указано біля ставки. Новіші ставки США, Індії, Китаю та Швейцарії: джерела в розділі «Мито, квота і ПДВ».</li>\n<li id="s-quota"><b>Квоти, дозволи й заборони.</b> Джерело вказано поруч із кожним правилом вище на сторінці.</li>\n')
R('step="0.01" inputmode="decimal"></label></div><small id="tnote">','step="any" inputmode="decimal"></label></div><small id="tnote">')
cut('<section class="band"><h3>Методика','<section class="band" id="src">','''<section class="band"><h2>Усі товари</h2><p id="covp" style="margin-top:14px"></p><div class="fl"><label>Назва або код<input id="aq" type="search"></label><label>Статус вивезення<select id="as"></select></label><label>Розділ УКТЗЕД<select id="ac"></select></label></div><div class="scroll" id="all"></div><button type="button" id="am" style="margin-top:14px"></button></section>
<section class="band det"><h3>Що перевірено, а що ні</h3><div id="cov"></div>
<h3 style="margin-top:26px">Методика та джерела</h3>
<p><b>Перелік товарів.</b> Чотиризначні групи, експорт яких з України у 2024 році становив щонайменше $10 000 за даними <a href="https://comtradeplus.un.org/">UN Comtrade</a>. Новіших річних даних Україна туди ще не подала. Назви груп скорочені, вони не є офіційним текстом УКТЗЕД.</p>
<p><b>Торгівля.</b> <a href="https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37">BACI, CEPII</a>, 2019–2024, вартість на умовах FOB. Шість груп, доданих до класифікації у 2022 році (2404, 8485, 8524, 8549, 8806, 8807), узято з імпорту країн у UN Comtrade за 2022–2024 роки; ця ціна вже містить доставку. Якщо країна не подала ваги, її в рейтингу цих груп немає. Показано ринки з імпортом від $50 000 хоча б в одному з трьох останніх років. Росію та Білорусь вилучено з ринків.</p>
<p><b>Ціна.</b> Орієнтир: фактична ціна українських поставок на цей ринок (медіана трьох останніх років) плюс базова доставка. Де таких поставок немає, береться середня ціна імпорту зі знижкою, типовою для українського товару, і 8% на доставку. Ці 8% є припущенням. Мито в цю ціну не входить: його додано, щоб показати ціну для покупця, і так само віднято з виручки. Тому звичайне мито вашу виручку не зменшує, а мито, вище за звичайне, зменшує. Нижче мито виручку не збільшує. Для ринків без українських поставок вважається, що конкуренти платять таке саме базове мито. Якщо в них є пільга, прогноз надто оптимістичний. Чотиризначна група змішує різні товари, тому замініть ціну своєю.</p>
<p><b>Мито.</b> <a href="https://wits.worldbank.org/">WITS / UNCTAD TRAINS</a>, рік указано біля ставки. Для групи це середнє, зважене за українським експортом. Новіші ставки враховано для США (Section 232), Індії (олія), Китаю (квоти на пшеницю й кукурудзу) і Швейцарії (промислові товари).</p>
<p><b>ПДВ.</b> Стандартні ставки: <a href="https://taxsummaries.pwc.com/quick-charts/value-added-tax-vat-rates">PwC</a>. Знижені: <a href="https://taxfoundation.org/data/all/eu/value-added-tax-vat-rates-europe/">Tax Foundation</a> і <a href="https://trykintsugi.com/vat-rates">Kintsugi</a>.</p>
<p><b>Доставка.</b> Це модель, а не тарифи перевізників: фура $1,3–2,6 за км, контейнер за відстанню, для сипких і наливних вантажів від 3 000 т на рік також судно. Воєнне страхування враховано лише в режимі атак.</p>
'''+ATK+'''
<p><b>Конвенції.</b> Учасники CMR, TIR, ATP: <a href="https://treaties.un.org/">реєстр договорів ООН</a>. Монреальська конвенція: перелік із Вікіпедії.</p>
<p>Прогноз орієнтовний: лише шість річних точок. Це тестова версія, а не юридична чи фінансова порада.</p></section>
''')
R('<script src="data.js"></script>','<script src="products.js"></script>')
R("X=window.EXPORT_DATA,Y=[2020,2021,2022,2023,2024,2025];","G=window.UEN_P,X={m:G.m},Y=[2019,2020,2021,2022,2023,2024],DB={};")
cut('// код: назва','const EU=','''const PR=Object.fromEntries(G.p.map(p=>[p[0],{n:p[1],x:p[2],st:p[3],r:p[4],p0:p[5],h:p[6]}]));
const LD={94:6,42:6,43:5,46:4,48:14,44:20,49:16,30:8,33:12,"06":8,"07":18,"08":18,"02":20,"03":20,"04":20,19:12,18:16,21:16,22:21,84:12,85:10,87:10,90:5,91:4,92:5,93:5,95:6,96:8,66:4,67:4,71:1,88:2,39:12,40:12,70:15};
const ldOf=p=>{const c=+p.slice(0,2);return p==='7308'||p==='7610'?14:p==='3923'||p==='6806'?6:LD[p.slice(0,2)]??(c>=61&&c<=65?8:c>=50&&c<=63?12:22)};
const BULK=new Set("1001 1002 1003 1004 1005 1007 1008 1201 1205 1206 2302 2303 2304 2306 1507 1512 1514 2501 2505 2507 2508 2517 2520 2523 2601 2602 2614 2618 2619 2701 2704 2710 3102 3105 7201 7202 7203 7206 7207 7208 7209 7210 7213 7214".split(" "));
const COLD=new Set("0201 0202 0203 0204 0206 0207 0302 0303 0304 0401 0403 0405 0406 0407 0408 0702 0703 0704 0706 0707 0708 0709 0710 0806 0808 0809 0810 0811 2004 2105".split(" "));
const NOSHIP={"2716":"Електроенергія передається мережею, тож модель доставки фурою чи судном тут не діє.","2711":"Газ іде трубою або цистернами. Модель доставки тут дуже приблизна.","8602":"Рухомий склад їде власним ходом. Модель доставки тут не підходить.","8606":"Рухомий склад їде власним ходом. Модель доставки тут не підходить.","8802":"Літальні апарати не перевозять фурами. Модель доставки тут не підходить."};
for(const c of["8901","8903","8904","8905","8906","8907"])NOSHIP[c]="Судна зазвичай ідуть своїм ходом або буксируються. Модель доставки тут не підходить.";
const CIF=new Set(G.cif),STL=new Set(G.steel),MAIN=new Set(G.main);
const SN={ban:'Заборонено',res:'Можна за умовами',nv:'Не перевірено повністю',ok:'Заборон не знайдено'};
const AS={ban:'заборона імпорту',no:'не допущено',dbt:'допуск під сумнівом',part:'допуск частковий',ok:'допуск знайдено',crt:'є форма сертифіката',nv:'допуск не перевірено'};
const srcs=a=>a.length?` <span class="src">Джерело: ${a.map(k=>`<a href="${G.s[k][1]}">${G.s[k][0]}</a>`).join('; ')}.</span>`:'';
const rul=(p,i)=>[...(EU.has(i)?G.r[p].e:[]),...(G.r[p].d[i]||[])],adm=(p,i)=>{const k=rul(p,i).map(x=>x[0]);return['ban','no','dbt','part','crt','ok'].find(q=>k.includes(q))||'nv'};
''')
R('const FOOD=new Set(["0409","151219","080232","0811","1806","1905","1902","200979","1101"]);','const isFood=p=>/^(02|03|04|07|08|09|10|11|15|16|17|18|19|20|21)/.test(p);')
cut('// Наказ №286','const SAN=','const MEP=Object.fromEntries(Object.entries(G.mep).map(([k,v])=>[k,{DAP:v[0],CIF:v[1],DDP:v[2]}]));\n')
cut('function ship(','// режим атак','''function ship(i,s,sc){const p=s.prod,M=X.m[i],k=M.k||8000,road=(M.r==="ECS"||EU.has(i))&&!SEA.has(i),z=COLD.has(p)?1.35:1,D=road?k*(RF[i]||1.3):Math.max(2500,k*1.6);
 const a=road?150+1.3*D:1600+.12*D,b=road?600+2.6*D:4700+.38*D,mid=(x,y)=>sc==="min"?x:sc==="max"?y:(x+y)/2,c=mid(a,b)*z,d=road?[D/700+1,D/450+5]:[D/800+10,D/450+25];
 const o={mode:road?'road':'box',road,D,c,kg:c/s.load/1000,days:mid(d[0],d[1])};
 if(BULK.has(p)&&(s.cap0||s.cap)>=3000){const S=Math.max(2500,k*1.6),t=mid(40+.0025*S,85+.006*S);if(t/1000<o.kg)return{mode:'bulk',road:false,D:S,c:t,kg:t/1000,days:mid(S/600+12,S/400+30)}}
 return o}
''')
cut('function duty(','const W={','''function duty(i,p,e,sc){ // [ставка, пояснення, надійність, мито в часи орієнтовної ціни, якщо інше]
 const t=e[5],m=t?t[0]:null,hid=t&&t[4],y=t?t[3]:0,rg=t&&t[2]>t[1]?`; у групі від ${n(t[1],1)} до ${n(t[2],1)}%`:'',max=sc==='max';
 if(i==='GB')return[0,'Велика Британія скасувала мито й тарифні квоти для України',true];
 const o=G.ov[i]?.[p];if(o)return[max?o[2]:sc==='min'?o[1]:o[0],o[3],o[4]];
 if(i==='CH'&&+p.slice(0,2)>24&&!/^(35|38)/.test(p))return[0,'Швейцарія скасувала мита на промислові товари з 2024 року',true];
 const ux=i==='US'&&G.usx[p];
 if(ux){const b=m??(sc==='min'?0:max?25:10),v=max&&t&&t[2]!=null?t[2]:b,k=max?ux[1]:ux[0];return[v+k,(m!=null?`загальна ставка ${n(v,1)}% за ${y} рік`:`загальної ставки в даних немає, припущено ${n(v,1)}%`)+(k?` плюс надбавка Section 232 ${k}%`:'; для частини кодів діє ще надбавка Section 232'),!!(k&&ux[2]&&m!=null),b]}
 if(EU.has(i)){
  if(STL.has(p))return max?[50,'поза квотою ЄС на сталь',true]:[0,'у межах квоти ЄС на сталь',true];
  const q=G.r[p].e.some(x=>x[0]==='quota');
  if(max)return m!=null?[m,(q?'поза квотою':'якщо не підтвердити походження')+`, загальна ставка ${y} рік`+rg,!hid]:[20,'поза преференцією, припущення',false];
  return q?[0,MAIN.has(p)?'у межах квоти ЄС для України':'у межах квоти ЄС або за Угодою про асоціацію; квота стосується частини кодів',MAIN.has(p)]:[0,'за Угодою про асоціацію; у переліку квот цієї групи немає, код перевірте в TARIC',false]}
 if(i==='AE'&&!max)return[0,'угода CEPA діє з 1 липня 2026 року; без мита близько 97% експорту, перевірте свій код',false];
 if(e[6]&&!e[6][1])return[max&&m!=null?m:e[6][0],max&&m!=null?'загальна ставка, якщо не підтвердити походження':'преференція для України за даними WITS',true];
 if(m!=null)return[max?t[2]:sc==='min'?t[1]:m,`загальна ставка за ${y} рік`+rg+(hid?'; частина ставок у сумі за кг, а не у відсотках':''),!hid&&t[2]-t[1]<=5];
 if(t)return[sc==='min'?5:max?50:20,'країна задає мито в сумі за кг, тож WITS не дає відсотка; це припущення',false];
 return[sc==='min'?0:max?25:10,'ставки для цієї країни в зібраних даних WITS немає; це припущення',false]}
''')
cut('const ex=p=>','function fc(v)','''const pr=x=>{const a=Math.abs(x);return n(x,a===0||a>=1e3?0:a>=1?2:a>=.1?3:4)},s2=x=>+x.toPrecision(2);
const ex=p=>{const a=PR[p].p0||med(Object.values(DB[p]||{}).map(e=>e[1]).filter(Boolean).concat(0).sort((x,y)=>y-x).slice(0,40))||1;return{prod:p,cost:+(a*.75).toPrecision(3),cap:s2(6e5/a/1000),load:ldOf(p),bud:60000,fix:15000,pos:100,base:'ua',days:60,goal:'bal',sc:'base',inc:'DAP',reg:'',ov:{},sel:null,all:false,atk:'on',...WK,wk:kw(a*.75)}};
const xdOf=(p,i)=>{const x=G.xd[p];return x?(EU.has(i)||i==='GB'?x[1]:x[0]):0};
let S,find='';
''')
cut('function cost(r,s,sc)','function calc(s)','''function cost(r,s,sc){ // гроші на кілограм для одного сценарію
 const o=s.ov[s.prod+r.i]||{},L=rt(ship(r.i,s,sc),s),T=duty(r.i,s.prod,r.e,sc),tar=o.tar??T[0],log=o.log??L.kg,q={L,T,tar,log};
 // орієнтир ціни не містить мита: додаємо звичайне мито; нижче мито не підвищує вашу виручку
 q.sell=(r.p+r.fr)*(1+Math.min(r.t0,tar)/100)*s.pos/100;q.con=s.inc==='DDP'?q.sell:q.sell/(1+tar/100);
 const inc=s.inc==='DDP'?'DDP':L.road?'DAP':'CIF',f=MEP[s.prod]?.[inc];q.f0=f;q.inc=inc;
 if(f&&q.con<f){q.up=q.con;q.con=f;q.sell=s.inc==='DDP'?f:f*(1+tar/100)}
 q.duty=q.sell-q.sell/(1+tar/100);q.net=q.sell-q.duty;q.xd=Math.max(0,q.net-log)*xdOf(s.prod,r.i)/100;q.ins=s.z?q.net*s.wi/100:0;q.unit=q.net-log-q.xd-q.ins-s.cost;q.mar=q.unit/q.net;return q}
''')
cut(' const D=X.d[s.prod],rows=[];','  const li=r.f.yi',''' const D=DB[s.prod]||{},rows=[];
 for(const i in D){const e=D[i];if(!(e[1]>0))continue;rows.push({i,e,M:X.m[i],raw:e[1],uap:e[4]>0?e[4]:null,big:Math.max(...e[0])>=1000})}
 if(!rows.length)return rows;
 const bg=rows.some(r=>r.big)?rows.filter(r=>r.big):rows,typ=med(bg.map(r=>r.raw)),qq=bg.filter(r=>r.uap).map(r=>r.uap/r.raw),disc=qq.length?Math.min(1,med(qq)):1,p0=PR[s.prod].p0,top=p0?Math.min(1.8*Math.max(typ,p0),2*p0):1.8*typ;
 for(const r of rows){const e=r.e;
  const own=s.base!=='avg'&&r.uap;r.f=fc(e[0]);r.disc=disc;r.p=Math.min(own?r.uap:s.base==='avg'?r.raw:r.raw*disc,top);r.odd=r.raw>1.8*typ||r.raw<.5*typ||(own?r.uap:r.raw*disc)>top;
  r.fr=CIF.has(s.prod)?0:own?ship(r.i,s,'base').kg:r.p*.08;{const T=duty(r.i,s.prod,e,'base');r.t0=T[3]??T[0]}
  Object.assign(r,cost(r,s,s.sc));r.ad=adm(s.prod,r.i);
  r.dear=r.up!=null&&r.con>r.raw*1.08*1.1;
''')
R("const li=r.f.yi,wl=(e.w[li]>0?e.w[li]:e.v[li]/r.raw)*1000","const li=r.f.yi,wl=(e[2]>0?e[2]:e[0][li]/r.raw)*1000")
R("(s.cost+r.log+r.ins+(s.inc","(s.cost+r.log+r.xd+r.ins+(s.inc")
R("r.ua=e.u?e.u[li]/e.v[li]:0;","r.ua=e[0][5]?Math.min(1,e[3][2]/e[0][5]):0;")
R("cl(r.log/r.sell/.3)","cl(r.log/r.net/.3)")
R("r.cap=r.unit<=0?35:SAN","r.cap=PR[s.prod].st==='ban'?5:r.ad==='ban'||r.ad==='no'?10:r.unit<=0?35:r.ad==='dbt'?40:SAN")
R("const L=10,Rr=14","const L=78,Rr=14")
R('<text x="${L}" y="${y(mx*q)-5}">','<text x="0" y="${y(mx*q)+5}">')
R("k==0?'start':k==N","k==N")
# render
cut("function render(){"," const F=R.filter(",'''function render(){
 const P=PR[S.prod];prod();
 if(!DB[S.prod]){$('head').textContent='Завантажую дані ринків…';return}
 Z=S.atk==='on'?eff(S,1):S;R=calc(Z);for(const q of document.querySelectorAll('.mk'))q.hidden=!R.length;if(!R.length){cur=null;$('head').textContent='Для цього товару немає даних про ринки';$('sub').textContent=S.prod==='2716'?'Для електроенергії світова база торгівлі не має даних про вагу, тому ціну за кілограм порахувати не можна. Правила вивезення наведено нижче.':'У зібраних даних торгівлі цієї групи немає. Правила вивезення наведено нижче.';$('rank').innerHTML='';$('more').hidden=true;return}
 cur=R.find(r=>r.i===S.sel)||R[0];const b=R[0],okk=r=>r.unit>0&&r.cap===100,good=R.filter(okk).length;
 $('head').textContent=P.st==='ban'?'Експорт цього товару заборонено':b.unit>0?`Перший ринок для перевірки: ${nm(b.i)}`:'За цих умов жоден ринок не прибутковий';
 $('sub').textContent=P.st==='ban'?'Нижче показано лише попит. Причину й джерело дивіться в правилах вивезення.':b.unit>0?`${P.n}: ${good} з ${R.length} ринків прибуткові за моделлю й без виявлених бар’єрів. Це не означає, що товар допущено: статус допуску вказано під назвою країни. Зірочка (*) означає, що ставка мита припущена або неточна.`:'Спробуйте знизити собівартість або підвищити ціну.';
''')
R("<span>${nm(r.i)}</span><span class=\"bar\">","<span>${nm(r.i)}<small class=\"mut\">${AS[r.ad]}</small></span><span class=\"bar\">")
R("${r.unit>0&&r.cap===100?'':'neg'}\">${r.unit<=0?'збиток'","${okk(r)?'':'neg'}\">${P.st==='ban'||r.ad==='ban'||r.ad==='no'?'заборона':r.unit<=0?'збиток'")
R("[[usd(r.e.v[r.f.yi]*K)","[[usd(r.f.last*K)")
R("n(r.vol/1000,r.vol<1e4?1:0)+' т'","tn(r.vol)")
R("function calc(s){","const tn=v=>{const t=v/1000;return t>=1?n(t,t<10?1:0)+' т':n(v,v<10?2:0)+' кг'};\nfunction calc(s){")
cut(" $('tbl').innerHTML="," $('pnote').textContent=",''' const e=r.e;$('tbl').innerHTML='<table><tr><th>Рік</th><th>Імпорт</th><th>З України</th></tr>'+Y.map((y,k)=>`<tr><td>${y}</td><td>${e[0][k]?usd(e[0][k]*K):'немає даних'}</td><td>${k>2?usd(e[3][k-3]*K):'–'}</td></tr>`).join('')+r.f.out.map((o,h)=>`<tr><td>${ly+h+1}, прогноз</td><td>${usd(o[0]*K)}</td><td>–</td></tr>`).join('')+'</table>';
 if(e[8]&&e[8].length){const mx=e[8][0][1]/1000,has=e[8].some(c=>c[0]==='UA');
  $('cnote').textContent=`Частки імпорту за 2024 рік. ${e[7]>.25?'Ринок сконцентрований: кілька постачальників тримають більшість.':e[7]>.15?'Помірна концентрація постачальників.':'Постачальників багато, домінування немає.'}`;
  $('comp').innerHTML=e[8].map(c=>row(nm(c[0])+(c[2]?` <small>$${pr(c[2])}/кг</small>`:''),c[1]/1000/mx*100,pc(c[1]/1000,1),c[0]==='UA'?'ua':'')).join('')+(has?'':row('Україна',r.ua/mx*100,pc(r.ua,1),'ua'))}
 else{$('cnote').textContent='Імпорт у 2024 році менший за $500 тис., тому конкурентів не показано. Відома лише частка України.';$('comp').innerHTML=row('Україна',r.ua*100,pc(r.ua,1),'ua')}
''')
cut(" $('pnote').textContent="," $('wf').innerHTML=",''' $('pnote').textContent=`${CIF.has(S.prod)?'З доставкою':'Без доставки'}: середня ціна імпорту $${pr(r.raw)}/кг, ${r.uap?`українські поставки $${pr(r.uap)}/кг`:'помітних українських поставок немає'}. Для покупця ваш товар із доставкою й митом коштує $${pr(r.sell)}/кг.`+(!r.uap&&S.base==='ua'&&r.disc<1?` Застосовано типову для українського товару знижку ${pc(1-r.disc)}.`:'')+(r.odd?' Ціна тут дуже відрізняється від інших ринків або від середньої ціни експорту з України. Можливо, це інший товар тієї самої групи, тому надто високу ціну обмежено.':'');
''')
R("['Собівартість',-Z.cost]].map(q=>row(q[0],Math.abs(q[1])/Math.max(r.sell,Z.cost)*100,(q[1]<0?'−':'')+'$'+n(Math.abs(q[1]),2)))","...(r.xd?[['Вивізне мито '+xdOf(S.prod,r.i)+'%',-r.xd]]:[]),['Собівартість',-Z.cost]].map(q=>row(q[0],Math.abs(q[1])/Math.max(r.sell,Z.cost)*100,(q[1]<0?'−':'')+'$'+pr(Math.abs(q[1]))))")
R("(r.unit<0?'−':'')+'$'+n(Math.abs(r.unit),2),'ua');","(r.unit<0?'−':'')+'$'+pr(Math.abs(r.unit)),'ua');")
R("$(k).value=Math.round(r[k]*100)/100","$(k).value=+r[k].toPrecision(3)")
R("Впишіть ставку митного брокера або перевізника, і рейтинг перерахується.","Впишіть ставку митного брокера або перевізника, і рейтинг перерахується. Мито, вище за звичайне, зменшує ваш прибуток; нижче його не збільшує.")
R("const alt=R.filter(q=>q!==r&&q.unit>0)","const alt=R.filter(q=>q!==r&&okk(q))")
R("const be=(Z.cost+r.log)/","const be=(Z.cost/(1-xdOf(S.prod,r.i)/100)+r.log)/")
R("${PR[S.prod][0]} (HS ${S.prod})","${P.n} (HS ${S.prod})")
R("<h3>Висновок</h3><p>${r.unit<=0","<p>Вивезення з України: ${SN[P.st].toLowerCase()}. Імпорт у країну: ${AS[r.ad]}.</p><h3>Висновок</h3><p>${P.st==='ban'?'Експорт цього товару з України зараз заборонено.':r.ad==='ban'||r.ad==='no'?'Країна не допускає цей товар з України, тож розрахунок має лише довідкове значення.':r.unit<=0")
R("'Ринок підходить для пріоритетної перевірки: шукайте перших покупців.'","'За цифрами ринок підходить для пріоритетної перевірки: підтвердьте допуск і шукайте перших покупців.'")
R("${n(r.vol/1000,1)} т на рік","${tn(r.vol)} на рік")
for a,b in(("$${n(be,2)}","$${pr(be)}"),("$${n(r.sell,2)}/кг у розрахунку.</li><li>Обсяг","$${pr(r.sell)}/кг у розрахунку.</li><li>Обсяг"),("$${n(qb.unit,2)}","$${pr(qb.unit)}"),("$${n(qa.unit,2)}","$${pr(qa.unit)}"),("$${n(r.log,2)}/кг.</li>","$${pr(r.log)}/кг.</li>"),("порівняти з $${n(r.sell,2)}/кг","порівняти з $${pr(r.sell)}/кг")): R(a,b)
R("'uen3',JSON","'uen4',JSON")
s=s.replace("r.e.v","r.e[0]").replace("${2020+k}","${2019+k}")
R("FOOD.has(S.prod)&&r.M.red","isFood(S.prod)&&r.M.red")
# extra
cut(" const w=[];if(SAN"," $('warn').innerHTML",''' const w=[];const P=PR[S.prod],ru=rul(S.prod,r.i);if(P.st==='ban')w.push('Експорт цього товару з України заборонено. Розрахунок нижче лише довідковий.');
 for(const x of ru)if(x[0]==='ban'||x[0]==='no')w.push(x[1]+srcs(x[2]));
 if(SAN.has(r.i))w.push('Потрібна санкційна перевірка країни, банку й покупця до будь-яких домовленостей.');
 if(NOSHIP[S.prod])w.push(NOSHIP[S.prod]+' Впишіть власну вартість доставки.');
 if(r.up!=null)w.push(`За ціною $${pr(r.up)}/кг експорт заборонено: контракт був би нижчим за мінімальну експортну ціну $${pr(r.f0)}/кг (${r.inc}, грудень 2026). У розрахунку ціну піднято до дозволеної.`+(r.dear?' Це дорожче за середній імпорт на ринку, тож продати буде важко.':''));
''')
R("un=r.L.road?'фуру':'контейнер'","un={road:'фуру',box:'контейнер',bulk:'тонну'}[r.L.mode]")
R("(r.L.road?'Фура, приблизно ':Z.z?","(r.L.road?'Фура, приблизно ':r.L.mode==='bulk'?(Z.z?'Доставка до Дунаю і балкер або танкер, приблизно ':'Доставка до порту і балкер або танкер, приблизно '):Z.z?")
R("<td>${n(q.L.c)}</td><td>${n(q.L.kg,2)}</td>","<td>${n(q.L.c)}</td><td>${pr(q.L.kg)}</td>")
R("+n(Math.abs(q.unit),2)}</td></tr>`","+pr(Math.abs(q.unit))}</td></tr>`")
R("$ за ${un}","$ за ${un}")
cut(" const e=r.e,li=[`<b>Мито"," li.push(`<b>ПДВ при імпорті",''' const e=r.e,t=e[5],li=[`<b>Мито в розрахунку: ${n(r.tar,1)}%.</b> ${r.T[1][0].toUpperCase()+r.T[1].slice(1)}.${r.T[2]?'':' Підтвердьте в брокера.'}`];
 if(t&&t[0]!=null&&t[0]!==r.tar)li.push(`Загальна ставка без преференції: ${n(t[0],1)}% (${t[3]}${t[4]?', неповна':''}).`);
 for(const x of ru)if(['quota','quota0','info'].includes(x[0]))li.push(x[1]+srcs(x[2]));
 if(EU.has(r.i)){if(ru.some(x=>x[0]==='quota'))li.push('Залишок квоти перевіряйте перед відвантаженням.')}else if(!ru.some(x=>x[0]==='quota'||x[0]==='quota0'))li.push('Квоти цієї країни не перевірено.');
 if(FTA.has(r.i)&&r.i!=='GB'&&!e[6]&&r.tar>0)li.push('З цією країною є угода про вільну торгівлю, але пільгової ставки для цього коду в даних немає. Вона може бути нижчою.');
''')
R("$${n(r.vkg,2)}/кг","$${pr(r.vkg)}/кг")
cut(" const a=[],p=S.prod;"," $('adm').innerHTML",''' const a=[],p=S.prod,ch=+p.slice(0,2);
 for(const x of ru)if(['ban','no','dbt','ok','part','crt','nv'].includes(x[0]))a.push(x[1]+srcs(x[2]));
 if(!a.length)a.push('<b>Допуск цього товару в цій країні не перевірено.</b> Потрібна відповідь її органу або покупця.');
 const tip=ch<=5||ch===16?'ветеринарний сертифікат, часто затвердження підприємства й аналізи на залишки':ch<=14?'фітосанітарний сертифікат, для їжі межі залишків пестицидів і мікотоксинів':ch<=22?'етикетка мовою країни: склад, алергени, поживна цінність; інколи реєстрація виробника':ch===23?'реєстрація виробника кормів і аналізи':ch===24?'акциз, ліцензії імпортера й особливе маркування':ch===30?'реєстрація лікарського засобу та ліцензія імпортера':ch===33||ch===34?'оцінка безпеки, реєстрація продукту й місцева відповідальна особа':ch>=28&&ch<=38?'паспорт безпеки, хімічна реєстрація (у ЄС це REACH) і правила перевезення небезпечних вантажів':ch===44||ch===46?'фітосанітарні вимоги й тара за стандартом ISPM 15':ch>=50&&ch<=65?'маркування складу волокон або матеріалів мовою країни':ch>=84&&ch<=90?'оцінка відповідності, технічна документація й маркування, у ЄС це CE':ch===95?'вимоги безпеки іграшок і маркування':ch===93?'дозволи на ввезення зброї':'технічні стандарти, сертифікат походження й маркування';
 a.push(`Що зазвичай потрібно для такої групи: ${tip}. Це загальна підказка, а не перевірена вимога цієї країни.`);
''')
R("if(p==='0811')l.push(c.includes('A')","if(COLD.has(p))l.push(c.includes('A')")
R("if(r.L.road){l.push","if(r.L.mode==='bulk')l.push('<b>Море навалом або наливом</b>: чартер і коносамент. Застосовне право, демередж і відповідальність визначає договір чартеру.','До порту вантаж іде залізницею або фурою за внутрішніми правилами.');\n else if(r.L.road){l.push")
# controls
R("const FN=['cost','cap','bud','fix','pos','days'];","const FN=['cost','cap','load','bud','fix','pos','days'];")
cut("function start(d){","$('reg').innerHTML=",'''window.UEN_D=(c,o)=>{Object.assign(DB,o);LC[c]?.()};
const LC={},LP={};
function load(c){return LP[c]??=new Promise((ok,no)=>{LC[c]=ok;const e=document.createElement('script');e.src=`d/${c}.js`;e.onerror=()=>{delete LP[c];no()};document.head.append(e)})}
async function pick(p,o,go){
 S=o?{...ex(p),...o,prod:p}:{...ex(p),...(S?{goal:S.goal,inc:S.inc,sc:S.sc,base:S.base,bud:S.bud,fix:S.fix,days:S.days,atk:S.atk,...Object.fromEntries(Object.keys(WK).filter(k=>k!=='wk').map(k=>[k,S[k]]))}:{})};fill();render();
 if(go)scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
 try{await load(p.slice(0,2))}catch{if(S.prod===p)$('head').textContent='Не вдалося завантажити дані. Оберіть товар ще раз.';return}
 if(S.prod!==p)return;if(!PR[p].p0&&!o){const q=ex(p);S.cost=q.cost;S.cap=q.cap;S.wk=q.wk;fill()}render()}
function prod(){const P=PR[S.prod],p=S.prod;$('pname').textContent=`${P.n}, код ${p}`;
 $('pst').innerHTML=`<span class="st ${P.st}">${SN[P.st]}</span> ${{ban:'Діє нульова експортна квота.',res:'Експорт можливий, якщо виконати умови нижче.',nv:'Заборон у прочитаних переліках немає, але частину правил не перевірено.',ok:'У прочитаних переліках квот, ліцензій, вивізних мит і мінімальних цін цієї групи немає. Це не дозвіл: свій десятизначний код підтвердьте в митного брокера.'}[P.st]}`;
 $('prul').innerHTML='<ul>'+P.r.map(x=>`<li>${x[1]}${srcs(x[2])}</li>`).join('')+`<li><b>З 1 січня 2027 року.</b> Чинна постанова діє до 31.12.2026. Станом на 24.12.2026 ухваленої постанови на 2027 рік не знайдено, лише проєкт від 15.12.2026. За ним невикористані ліцензії 2026 року діяли б до 01.03.2027. Перед відвантаженням перевірте ухвалений текст.${srcs(['k1795','d27'])}</li></ul>`;
 $('pexp').textContent=`Експорт з України: ${usd(P.x[0]*1e3)} у 2022, ${usd(P.x[1]*1e3)} у 2023, ${usd(P.x[2]*1e3)} у 2024 році.`+(P.p0?` Середня ціна $${pr(P.p0)}/кг.`:'')+' Найбільші коди:';
 const m=P.h[0]?.[1]||1;$('ph6').innerHTML=P.h.map(h=>row(h[0].slice(0,4)+' '+h[0].slice(4),h[1]/m*100,usd(h[1]*1e3))).join('')}
const norm=x=>x.toLowerCase().replace(/[’`ʼ]/g,"'"),hit=(q)=>{q=norm(q).trim();if(!q)return G.p;const d=q.replace(/[\\s.]/g,'');if(/^\\d+$/.test(d))return G.p.filter(p=>d.length>=4?p[0]===d.slice(0,4):p[0].startsWith(d));const w=q.split(/\\s+/).map(x=>x.length>5?x.slice(0,-1):x);return G.p.filter(p=>w.every(x=>norm(p[1]).includes(x)))};
const byx=a=>[...a].sort((x,y)=>y[2][2]-x[2][2]);
const outm=q=>{const d=q.replace(/[\\s.]/g,''),t=norm(q).trim(),k=/^\\d{4,}$/.test(d)?d.slice(0,4):Object.keys(G.out).find(c=>G.out[c]&&t.length>2&&norm(G.out[c][3]).includes(t));if(!(k in G.out))return '';const o=G.out[k];return o?`<li><p><b>${k} ${o[0]}: заборонено.</b> ${o[1]}${srcs(o[2])}</p></li>`:`<li><p>Код ${k}: у 2024 році експорт з України був меншим за $10 000 або його не було, тому групу не розраховано й не перевірено.</p></li>`};
const pnm=p=>PR[p].n,CATS=[['','Усі'],['01-24','Продукти й напої'],['25-27','Мінерали й паливо'],['28-40','Хімія, ліки, пластик'],['41-49','Дерево, папір, шкіра'],['50-67','Одяг і взуття'],['68-71','Кераміка й скло'],['72-83','Метали'],['84-93','Техніка й транспорт'],['94-97','Меблі та інше']];
function items(q,c){const [lo,hi]=c.split('-'),all=byx(hit(q)).filter(p=>(!c||p[0].slice(0,2)>=lo&&p[0].slice(0,2)<=hi)&&(q.trim()||p[3]!=='ban')),a=all.slice(0,q.trim()||c?40:20).map(p=>[p[0],p[1],p[0],SN[p[3]]+' · експорт '+usd(p[2][2]*1e3)]);a.total=all.length;if(q.trim()&&!(/\\d/.test(q)&&a.length))a.pre=outm(q);return a}
const none=()=>'<li><p>Спробуйте коротше слово, перші чотири цифри коду або категорію «Усі». Груп з експортом до $10 000 у 2024 році тут немає.</p></li>';
let am=20;
function atab(){const a=byx(hit($('aq').value)).filter(p=>(!$('as').value||p[3]===$('as').value)&&(!$('ac').value||p[0].startsWith($('ac').value)));
 $('all').innerHTML=a.length?'<table><tr><th>Код</th><th>Товар</th><th>Експорт 2024</th><th>Вивезення</th></tr>'+a.slice(0,am).map(p=>`<tr><td>${p[0]}</td><td><button type="button" data-p="${p[0]}">${p[1]}</button></td><td>${usd(p[2][2]*1e3)}</td><td><span class="st ${p[3]}">${SN[p[3]]}</span></td></tr>`).join('')+'</table>':'<p>За цими умовами товарів немає.</p>';
 $('am').hidden=a.length<=am;$('am').textContent=`Показати ще (${Math.min(50,a.length-am)} з ${a.length-am})`}
{const c=G.cov,k=c.st,a=c.adm;
 $('covp').textContent=`${n(c.hs)} товарні групи. Заборонено ${k.ban}, можна за умовами ${k.res}, частину правил не перевірено для ${k.nv}, заборон не знайдено для ${k.ok}.`;
 $('cov').innerHTML='<ul>'+[`Товари: усі ${n(c.hs)} групи звірено з переліками квот, ліцензій, вивізних мит і мінімальних цін на 2026 рік. Поза переліком лишилися ${c.out} груп з експортом до $10 000 у 2024 році.`,
 `Для ${k.nv} груп не перевірено додаткові правила: контроль товарів подвійного використання або вивезення електроенергії. Списки подвійного використання прочитано, але кодів УКТЗЕД у них немає.`,
 `Ринки: ${n(c.pairs)} пар «товар і країна» мають дані про попит. ${c.none===1?'Лише для електроенергії':`Для ${c.none} груп`} таких даних немає, показано тільки правила вивезення.`,
 `Мито: для ${n(c.dutye)} пар є ставка або правило, для решти ${n(c.pairs-c.dutye)} використано позначене припущення. Ставки здебільшого за 2021 рік, найстаріші за 2015-й. Свіжі зміни враховано для ${n(c.ch)} пар зі Швейцарією, ${n(c.usx)} зі США та ${n(c.ov)} з Індією й Китаєм.`,
 `Квоти на імпорт: перевірено для ЄС (${n(c.quota)} пар) і Великої Британії (${n(c.gb)}), а також ${n(c.qx)} пар із Китаєм і Молдовою. Квоти інших країн не перевірено.`,
 `Санітарний допуск: знайдено для ${n(a.ok)} пар, частковий для ${n(a.part)}, відмову для ${n(a.no)}, сумнівний для ${n(a.dbt)}. Ще ${n(a.ban)} пар мають заборону імпорту за повідомленнями ЗМІ. Для решти ${n(a.nv)} пар допуск не перевірено.`,
 `Ще для ${n(a.crt)} пар поза ЄС відомо лише, що з країною погоджено форму ветеринарного сертифіката. Це не дозвіл на ввезення.`,
 'Технічні стандарти, санкційні списки покупців і податки, крім ПДВ, не перевірено для жодної країни.'].map(x=>`<li>${x}</li>`).join('')+'</ul>'}
function start(d){let o=d&&d.prod?d:null;if(!o)try{o=JSON.parse(localStorage.getItem('uen4'))}catch{}
 if(o&&PR[o.prod])pick(o.prod,o);else pick('0409');if(!(d&&d.prod))ask(!!(o&&PR[o.prod]))}
$('as').innerHTML='<option value="">Усі статуси</option>'+Object.entries(SN).map(x=>`<option value="${x[0]}">${x[1]}</option>`).join('');
$('ac').innerHTML='<option value="">Усі розділи</option>'+[...new Set(G.p.map(p=>p[0].slice(0,2)))].map(c=>`<option>${c}</option>`).join('');
for(const k of['aq','as','ac'])$(k).oninput=()=>{am=20;atab()};
$('am').onclick=()=>{am+=50;atab()};$('all').onclick=e=>{const b=e.target.closest('button');if(b)pick(b.dataset.p,null,true)};atab();
''')
R("window.UEN={calc,ex,PR,cost,ship,duty,","window.UEN={calc,ex,PR,load,DB,adm,cost,ship,duty,")
R("t=v=>n(v/1000,v<1e4?v<1e3?2:1:0)+' т',p=x=>(x<0?'−':'')+'$'+n(Math.abs(x),Math.abs(x)<1?3:2)","t=tn,p=x=>(x<0?'−':'')+'$'+pr(Math.abs(x))")
R("const s=$('ch'),w=","const s=$('ch');if(!r0())return;const w=")
R("function draw(){","const r0=()=>cur&&S&&DB[S.prod];\nfunction draw(){")
R('<div class="two flt">','<div class="two flt mk">')
R('<section class="band det"><h2 id="mname">','<section class="band det mk"><h2 id="mname">')
R('<section class="band g">','<section class="band g mk">')
R('<section class="band det"><div class="rep">','<section class="band det mk"><div class="rep">')
R('</style>','[hidden]{display:none!important}</style>')
R('max="300"','max="3000"')
open(P,'w',encoding='utf8',newline='\n').write(s)
