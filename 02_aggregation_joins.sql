SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) compliance_pct FROM orders;
SELECT ROUND(COUNT(*)*100.0/(SELECT COUNT(delivery_minutes) FROM orders),2) strict_under_10_pct FROM orders WHERE delivery_minutes<10;
SELECT d.city,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o JOIN dark_stores d USING(store_id) WHERE o.status='Delivered' GROUP BY d.city;
SELECT d.cluster,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o JOIN dark_stores d USING(store_id) WHERE o.status='Delivered' GROUP BY d.cluster;
SELECT h.band,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' GROUP BY h.band;
SELECT category,ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) compliance_pct FROM orders WHERE status='Delivered' GROUP BY category HAVING COUNT(delivery_minutes)>1000;
SELECT d.store_name,COUNT(o.order_id) orders_handled FROM dark_stores d LEFT JOIN orders o USING(store_id) GROUP BY d.store_id ORDER BY orders_handled;
