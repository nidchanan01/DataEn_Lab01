import duckdb

duckdb.sql('''
SELECT COUNT(*) AS total_rows
FROM read_csv_auto('Electric_Vehicle_Population_Data.csv')
''').show()
