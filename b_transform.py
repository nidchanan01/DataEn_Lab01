import duckdb

duckdb.sql("""
COPY (
    SELECT "County",
           "Model Year",
           "Make",
           "Model",
           "Electric Vehicle Type",
           "Electric Range"
    FROM read_csv_auto('Electric_Vehicle_Population_Data.csv')
    WHERE "Model Year" BETWEEN 2012 AND 2022
      AND "County" IN ('King','Snohomish','Pierce','Clark','Thurston',
                       'Kitsap','Whatcom','Spokane','Benton','Island','Skagit')
) TO 'ev_clean.parquet' (FORMAT PARQUET)
""")

print("ตรวจไฟล์ที่เขียนได้")
duckdb.sql("""
SELECT COUNT(*) AS rows,
       MIN("Model Year") AS min_year,
       MAX("Model Year") AS max_year,
       COUNT(DISTINCT "County") AS counties
FROM 'ev_clean.parquet'
""").show()
