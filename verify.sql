-- Expected counts from deterministic seed-1010 dataset
SELECT COUNT(*) AS dark_store_count FROM dark_stores; -- 13
SELECT COUNT(*) AS hour_band_hours FROM hour_bands; -- 17
SELECT COUNT(*) AS order_count FROM orders; -- 6000
SELECT status,COUNT(*) AS order_count FROM orders GROUP BY status; -- Cancelled 384; Delivered 5616
