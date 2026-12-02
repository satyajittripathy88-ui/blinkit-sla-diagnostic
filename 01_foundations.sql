SELECT * FROM dark_stores WHERE city='Mumbai';
SELECT DISTINCT cluster FROM dark_stores ORDER BY cluster;
SELECT * FROM dark_stores WHERE store_name LIKE 'Powai%';
SELECT order_id,delivery_minutes FROM orders WHERE delivery_minutes IS NOT NULL ORDER BY delivery_minutes DESC,order_id ASC LIMIT 5;
SELECT * FROM orders WHERE delivery_minutes BETWEEN 11 AND 15;
SELECT * FROM orders WHERE delivery_minutes IS NULL;
SELECT order_id,delivery_minutes,delivery_minutes-10 AS minutes_over_sla FROM orders WHERE delivery_minutes IS NOT NULL;
