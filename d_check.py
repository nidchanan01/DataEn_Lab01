import duckdb

duckdb.sql("""
SELECT "Model Year",
       "Electric Vehicle Type" AS type,
       COUNT(*) AS total,
       COUNT(*) FILTER (WHERE "Electric Range" > 0) AS has_range,
       ROUND(AVG("Electric Range") FILTER (WHERE "Electric Range" > 0), 1) AS avg_range
FROM 'ev_clean.parquet'
WHERE "Model Year" IN (2012, 2022)
GROUP BY ALL
ORDER BY "Model Year", type
""").show()
