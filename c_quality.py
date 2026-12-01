import duckdb

print("1) row count และ year range")
duckdb.sql("""
SELECT COUNT(*) AS row_count,
       MIN("Model Year") AS min_year,
       MAX("Model Year") AS max_year
FROM 'ev_clean.parquet'
""").show()

print("2) missing fields (NULL) ทั้ง 6 คอลัมน์")
duckdb.sql("""
SELECT COUNT(*) - COUNT("County") AS null_county,
       COUNT(*) - COUNT("Model Year") AS null_year,
       COUNT(*) - COUNT("Make") AS null_make,
       COUNT(*) - COUNT("Model") AS null_model,
       COUNT(*) - COUNT("Electric Vehicle Type") AS null_type,
       COUNT(*) - COUNT("Electric Range") AS null_range
FROM 'ev_clean.parquet'
""").show()

print("3) ค่า Electric Range เป็น 0 (ไม่ใช่ NULL แต่อาจหมายถึงไม่มีข้อมล)")
duckdb.sql("""
SELECT COUNT(*) AS range_zero
FROM 'ev_clean.parquet'
WHERE "Electric Range" = 0
""").show()
