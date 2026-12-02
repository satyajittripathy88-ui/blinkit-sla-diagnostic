import sqlite3,csv
from pathlib import Path
p=Path(__file__).resolve().parent; db=sqlite3.connect(p/'blinkit_sla.db'); db.row_factory=sqlite3.Row
def export(name,sql,args=()):
 rows=db.execute(sql,args).fetchall()
 with (p/name).open('w',newline='',encoding='utf-8') as f:
  w=csv.writer(f); w.writerow(rows[0].keys() if rows else []); w.writerows([tuple(r) for r in rows])
 print(name,len(rows))
cte='''WITH m AS (SELECT d.city,d.cluster,h.band,d.cluster||' - '||h.band cell_label,COUNT(o.delivery_minutes) delivered_orders,SUM(o.within_sla) within_sla_orders,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct,ROUND(AVG(o.delivery_minutes),2) avg_minutes FROM orders o JOIN dark_stores d USING(store_id) JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' GROUP BY d.city,d.cluster,h.band HAVING COUNT(o.delivery_minutes)>=150),r AS (SELECT *,RANK() OVER(PARTITION BY city ORDER BY compliance_pct) rank_in_city,RANK() OVER(ORDER BY compliance_pct) rank_overall FROM m) '''
export('cluster_band_cells.csv',cte+'SELECT city,cluster,band,cell_label,delivered_orders,within_sla_orders,compliance_pct,avg_minutes,rank_overall FROM r ORDER BY rank_overall')
export('daily_compliance.csv',"SELECT order_date,COUNT(delivery_minutes) delivered_orders,ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) compliance_pct FROM orders GROUP BY order_date ORDER BY order_date")
export('category_compliance.csv',"SELECT category,COUNT(delivery_minutes) delivered_orders,ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) compliance_pct FROM orders WHERE status='Delivered' GROUP BY category ORDER BY compliance_pct")
export('kpi_summary.csv',"SELECT (SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) FROM orders) overall_compliance_pct,(SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) FROM orders WHERE order_date BETWEEN '2026-10-05' AND '2026-10-11') first_7_days_pct,(SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) FROM orders WHERE order_date BETWEEN '2026-10-26' AND '2026-11-01') last_7_days_pct")
focus=db.execute(cte+'SELECT city,cluster,band FROM r WHERE rank_in_city=1 OR rank_overall=(SELECT MAX(rank_overall) FROM r)').fetchall(); terms=[]; args=[]
for x in focus: terms.append('(d.city=? AND d.cluster=? AND h.band=?)'); args += [x['city'],x['cluster'],x['band']]
export('focus_delivery_minutes.csv',"SELECT o.order_id,d.city,d.cluster,h.band,o.delivery_minutes FROM orders o JOIN dark_stores d USING(store_id) JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' AND ("+' OR '.join(terms)+') ORDER BY d.cluster,h.band,o.order_id',args)
db.close()