"""python audit/check.py /path/to/USDA_SR_Legacy_csv_dir  (requires beautifulsoup4)"""
from bs4 import BeautifulSoup
import csv,sys,re
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[1]
src=Path(sys.argv[1])
h=BeautifulSoup((base/'kiadas/AHEI_kezikonyv.html').read_text(encoding='utf8'),'html.parser')
def rows(name):
 with (src/(name+'.csv')).open(encoding='utf-8-sig') as f:yield from csv.DictReader(f)
mapping={int(r['NDB_number']):r['fdc_id'] for r in rows('sr_legacy_food')}
ids={}
for tr in h.select('section table tbody tr:has(a[href*="fdc.nal.usda.gov/food-details/"])'):
 key=tr.td.text.lower()
 link=tr.a
 ids[key]=mapping[int(link.text)]
 assert '/'+ids[key]+'/' in link['href']
assert len(ids)==36 and len(h.select('.meal'))==28
fields=[1008,1003,1004,1005,1079,1093,1087,1089,1090,1092,1095,1103,1178,1190,1114,1272,1278,1293,1258]
nd={fid:{} for fid in ids.values()}
for r in rows('food_nutrient'):
 fid=r['fdc_id'];n=int(r['nutrient_id'])
 if fid in nd and n in fields:nd[fid][n]=float(r['amount'])
def calc(m):
 return {n:sum(g*nd[ids[k]][n]/100 for k,g in m.items() if not (n==1114 and k=='1%-os tej')) for n in fields}
shop=Counter()
for x in h.select('.buy label'):
 name,g,_=x.text.rsplit(' ',2);shop[name.lower()]+=int(g)
total=Counter()
for i,day in enumerate(h.select('#p35 tbody tr')[:7]):
 quantities=Counter({'konyhasó':int(i!=4)})
 for meal in h.select('#p'+str(26+i)+' .meal'):
  m=Counter()
  for part in meal.select_one('.ing').text.split(' · '):
   key,g,_=part.rsplit(' ',2);m[key]+=int(g)
  assert abs(calc(m)[1008]-int(re.search(r'(\d+) kcal',meal.small.text)[1]))<=.500001
  quantities.update(m)
 total.update(quantities)
 v=calc(quantities);a=[v[n] for n in fields[:5]]+[v[1093]*.0025]
 expected=[float(x.text.replace(',','.')) for x in day.select('td')[1:]]
 assert all(abs(x-y)<=eps for x,y,eps in zip(a,expected,[.500001]*5+[.050001]))
 print(day.td.text,*[round(x,3) for x in a])
assert total==shop
mean={k:v/7 for k,v in calc(total).items()}
for n,r in zip(fields[6:15],h.select('#p36 table:first-of-type tbody tr')[:9],strict=True):
 v=r.select('td')[1].text.split()[0].replace(',','.')
 assert abs(float(v)-mean[n])<=(.050001 if '.' in v else .500001)
 print(r.td.text, round(mean[n],4))
print('EPA+DHA (mg)',(mean[1272]+mean[1278])*1000,'PUFA (%)',(mean[1293]-mean[1272]-mean[1278])*900/mean[1008])
print(len(total),'alapanyag, napi átlagok',mean)
