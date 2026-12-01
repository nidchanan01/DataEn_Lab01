import duckdb

print("E1) สัดส่วน BEV ต่อปี")
duckdb.sql("""
SELECT "Model Year",
       COUNT(*) AS total,
       COUNT(*) FILTER (WHERE "Electric Vehicle Type" LIKE 'Battery%') AS bev,
       ROUND(100.0 * COUNT(*) FILTER (WHERE "Electric Vehicle Type" LIKE 'Battery%')
             / COUNT(*), 1) AS bev_pct
FROM 'ev_clean.parquet'
GROUP BY "Model Year"
ORDER BY "Model Year"
""").show()

print("E2) 5 ยี่ห้อที่มีรถมากสุด รุ่นปี 2022")
duckdb.sql("""
SELECT "Make", COUNT(*) AS vehicles
FROM 'ev_clean.parquet'
WHERE "Model Year" = 2022
GROUP BY "Make"
ORDER BY vehicles DESC
LIMIT 5
""").show()

print("E3) county ที่สัดส่วน BEV สงสุด รุ่นปี 2022")
duckdb.sql("""
SELECT "County",
       COUNT(*) AS total,
       ROUND(100.0 * COUNT(*) FILTER (WHERE "Electric Vehicle Type" LIKE 'Battery%')
             / COUNT(*), 1) AS bev_pct
FROM 'ev_clean.parquet'
WHERE "Model Year" = 2022
GROUP BY "County"
ORDER BY bev_pct DESC
""").show()
