import duckdb

duckdb.sql("""
SELECT "County", COUNT(*) AS vehicles
FROM read_csv_auto('Electric_Vehicle_Population_Data.csv')
WHERE "Model Year" BETWEEN 2012 AND 2022
GROUP BY "County"
ORDER BY vehicles DESC
LIMIT 15
""").show()
