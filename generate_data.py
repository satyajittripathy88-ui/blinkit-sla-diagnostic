import sqlite3, random
from datetime import date, datetime, timedelta
rng=random.Random(1010); db=sqlite3.connect('blinkit_sla.db'); c=db.cursor()
c.executescript('''DROP TABLE IF EXISTS dark_stores; DROP TABLE IF EXISTS hour_bands; DROP TABLE IF EXISTS orders; CREATE TABLE dark_stores(store_id INTEGER PRIMARY KEY,store_name TEXT,city TEXT,cluster TEXT); CREATE TABLE hour_bands(hour_text TEXT PRIMARY KEY,band TEXT); CREATE TABLE orders(order_id INTEGER PRIMARY KEY,store_id INTEGER,order_ts TEXT,order_date TEXT,category TEXT,status TEXT,delivery_minutes INTEGER,within_sla INTEGER);''')
stores=[(1,'Andheri West 1','Mumbai','Andheri'),(2,'Andheri East 2','Mumbai','Andheri'),(3,'Powai Lake 1','Mumbai','Powai'),(4,'Powai Hiranandani 2','Mumbai','Powai'),(5,'Thane Ghodbunder 1','Mumbai','Thane'),(6,'Thane Naupada 2','Mumbai','Thane'),(7,'Koramangala 5th Block','Bengaluru','Koramangala'),(8,'Koramangala 8th Block','Bengaluru','Koramangala'),(9,'Whitefield Main','Bengaluru','Whitefield'),(10,'Whitefield ITPL','Bengaluru','Whitefield'),(11,'Indiranagar 100ft','Bengaluru','Indiranagar'),(12,'Indiranagar CMH','Bengaluru','Indiranagar'),(13,'Powai Annex (not yet live)','Mumbai','Powai')]
c.executemany('INSERT INTO dark_stores VALUES (?,?,?,?)',stores)
bands={}; [bands.update({h:'Morning'}) for h in range(6,11)]; [bands.update({h:'Lunch'}) for h in range(11,15)]; [bands.update({h:'Afternoon'}) for h in range(15,19)]; [bands.update({h:'Evening'}) for h in range(19,23)]
c.executemany('INSERT INTO hour_bands VALUES (?,?)',[(f'{h:02d}',bands[h]) for h in sorted(bands)])
cats=['Dairy & Bread','Fruits & Vegetables','Snacks & Beverages','Personal Care','Household']; cw=[.30,.22,.24,.12,.12]; hours=sorted(bands); hw=[.04,.05,.05,.04,.04,.07,.07,.06,.06,.05,.05,.05,.05,.08,.09,.09,.06]
live=[s for s in stores if s[0]!=13]; start=date(2026,10,5); base={'Morning':-.3,'Lunch':.6,'Afternoon':0.0,'Evening':.8}; orders=[]
for oid in range(1,6001):
 s=rng.choice(live); sid,cluster=s[0],s[3]; day=rng.randint(0,27); hour=rng.choices(hours,weights=hw,k=1)[0]; minute=rng.randint(0,59); d=start+timedelta(days=day); ts=datetime(d.year,d.month,d.day,hour,minute,rng.randint(0,59)); cat=rng.choices(cats,weights=cw,k=1)[0]; band=bands[hour]
 if rng.random()<.06: orders.append((oid,sid,ts.strftime('%Y-%m-%d %H:%M:%S'),d.isoformat(),cat,'Cancelled',None,None)); continue
 ramp=day/27.0; raw=rng.gauss(8.3,1.7)+base[band]
 if cat=='Fruits & Vegetables': raw+=1.5
 if cluster=='Andheri' and band=='Evening' and rng.random()<.15+.45*ramp: raw+=6.5
 if cluster=='Whitefield' and band=='Lunch': raw+=1.0+1.5*ramp
 if cluster=='Koramangala' and band=='Evening' and rng.random()<.10+.30*ramp: raw+=5.0
 mins=max(3,int(round(raw)))
 if mins==11 and rng.random()<.35: mins=10
 orders.append((oid,sid,ts.strftime('%Y-%m-%d %H:%M:%S'),d.isoformat(),cat,'Delivered',mins,1 if mins<=10 else 0))
c.executemany('INSERT INTO orders VALUES (?,?,?,?,?,?,?,?)',orders); db.commit(); db.close(); print('blinkit_sla.db created.')