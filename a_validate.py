import duckdb

f = "Electric_Vehicle_Population_Data.csv"

print("1) rows / ปี / county")
duckdb.sql(f"""
SELECT COUNT(*) AS total_rows,
       MIN("Model Year") AS min_year,
       MAX("Model Year") AS max_year,
       COUNT(DISTINCT "County") AS counties
FROM read_csv_auto('{f}')
""").show()

print("2) NULL ในแต่ละคอลัมน์")
duckdb.sql(f"""
SELECT COUNT(*) - COUNT("County") AS null_county,
       COUNT(*) - COUNT("Model") AS null_model,
       COUNT(*) - COUNT("Electric Utility") AS null_utility
FROM read_csv_auto('{f}')
""").show()

print("3) key ้ำ")
duckdb.sql(f"""
SELECT COUNT(*) - COUNT(DISTINCT "DOL Vehicle ID") AS duplicate_keys
FROM read_csv_auto('{f}')
""").show()
