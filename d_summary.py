import duckdb

print("1) ภาพรวม 11 county: ปี 2012 เทียบ 2022")
duckdb.sql("""
SELECT COUNT(*) FILTER (WHERE "Model Year" = 2012) AS vehicles_2012,
       COUNT(*) FILTER (WHERE "Model Year" = 2022) AS vehicles_2022,
       ROUND(100.0 * (COUNT(*) FILTER (WHERE "Model Year" = 2022)
                    - COUNT(*) FILTER (WHERE "Model Year" = 2012))
             / COUNT(*) FILTER (WHERE "Model Year" = 2012), 1) AS pct_change,
       ROUND(AVG("Electric Range") FILTER (WHERE "Model Year" = 2012 AND "Electric Range" > 0), 1) AS avg_range_2012,
       ROUND(AVG("Electric Range") FILTER (WHERE "Model Year" = 2022 AND "Electric Range" > 0), 1) AS avg_range_2022
FROM 'ev_clean.parquet'
""").show()

print("2) แยกรายละ county")
duckdb.sql("""
SELECT "County",
       COUNT(*) FILTER (WHERE "Model Year" = 2012) AS v2012,
       COUNT(*) FILTER (WHERE "Model Year" = 2022) AS v2022,
       ROUND(100.0 * (COUNT(*) FILTER (WHERE "Model Year" = 2022)
                    - COUNT(*) FILTER (WHERE "Model Year" = 2012))
             / NULLIF(COUNT(*) FILTER (WHERE "Model Year" = 2012), 0), 1) AS pct_change
FROM 'ev_clean.parquet'
GROUP BY "County"
ORDER BY v2022 DESC
""").show()
