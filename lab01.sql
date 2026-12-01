-- ===== A. VALIDATE =====
CREATE OR REPLACE TABLE ev_raw AS
SELECT * FROM read_csv_auto('data/raw/Electric_Vehicle_Population_Data.csv');

SELECT COUNT(*) AS total_rows,
       MIN("Model Year") AS min_year,
       MAX("Model Year") AS max_year,
       COUNT(DISTINCT "County") AS counties
FROM ev_raw;

SELECT COUNT(*) - COUNT("County") AS null_county,
       COUNT(*) - COUNT("Model") AS null_model,
       COUNT(*) - COUNT("Electric Utility") AS null_utility
FROM ev_raw;

SELECT COUNT(*) - COUNT(DISTINCT "DOL Vehicle ID") AS duplicate_keys
FROM ev_raw;

-- ===== B. TRANSFORM (11 counties, 2012-2022, 6 fields -> Parquet) =====
CREATE OR REPLACE TABLE ev_clean AS
SELECT "County", "Model Year", "Make", "Model",
       "Electric Vehicle Type", "Electric Range"
FROM ev_raw
WHERE "Model Year" BETWEEN 2012 AND 2022
  AND "County" IN ('King','Snohomish','Pierce','Clark','Thurston',
                   'Kitsap','Whatcom','Spokane','Benton','Island','Skagit');

COPY ev_clean TO 'data/processed/ev_clean.parquet' (FORMAT PARQUET);

-- ===== C. QUALITY (read from the parquet file) =====
SELECT COUNT(*) AS row_count,
       MIN("Model Year") AS min_year,
       MAX("Model Year") AS max_year
FROM read_parquet('data/processed/ev_clean.parquet');

SELECT COUNT(*) - COUNT("County") AS null_county,
       COUNT(*) - COUNT("Model Year") AS null_year,
       COUNT(*) - COUNT("Make") AS null_make,
       COUNT(*) - COUNT("Model") AS null_model,
       COUNT(*) - COUNT("Electric Vehicle Type") AS null_type,
       COUNT(*) - COUNT("Electric Range") AS null_range
FROM read_parquet('data/processed/ev_clean.parquet');

SELECT COUNT(*) AS range_zero
FROM read_parquet('data/processed/ev_clean.parquet')
WHERE "Electric Range" = 0;

-- ===== D. SUMMARY (2012 vs 2022, % change, per county) =====
SELECT "County",
       COUNT(*) FILTER (WHERE "Model Year" = 2012) AS v2012,
       COUNT(*) FILTER (WHERE "Model Year" = 2022) AS v2022,
       ROUND(100.0 * (COUNT(*) FILTER (WHERE "Model Year" = 2022)
                    - COUNT(*) FILTER (WHERE "Model Year" = 2012))
             / NULLIF(COUNT(*) FILTER (WHERE "Model Year" = 2012), 0), 1) AS pct_change
FROM read_parquet('data/processed/ev_clean.parquet')
GROUP BY "County"
ORDER BY v2022 DESC, "County" ASC;

COPY (
  SELECT "County",
         COUNT(*) FILTER (WHERE "Model Year" = 2012) AS v2012,
         COUNT(*) FILTER (WHERE "Model Year" = 2022) AS v2022,
         ROUND(100.0 * (COUNT(*) FILTER (WHERE "Model Year" = 2022)
                      - COUNT(*) FILTER (WHERE "Model Year" = 2012))
               / NULLIF(COUNT(*) FILTER (WHERE "Model Year" = 2012), 0), 1) AS pct_change
  FROM read_parquet('data/processed/ev_clean.parquet')
  GROUP BY "County"
  ORDER BY v2022 DESC, "County" ASC
) TO 'data/output/summary.csv' (HEADER, DELIMITER ',');

-- ===== E. ANALYZE =====
-- E1: BEV share per model year
SELECT "Model Year",
       COUNT(*) AS total,
       COUNT(*) FILTER (WHERE "Electric Vehicle Type" LIKE 'Battery%') AS bev,
       ROUND(100.0 * COUNT(*) FILTER (WHERE "Electric Vehicle Type" LIKE 'Battery%')
             / COUNT(*), 1) AS bev_pct
FROM read_parquet('data/processed/ev_clean.parquet')
GROUP BY "Model Year"
ORDER BY "Model Year";

-- E2: top 5 makes, model year 2022
SELECT "Make", COUNT(*) AS vehicles
FROM read_parquet('data/processed/ev_clean.parquet')
WHERE "Model Year" = 2022
GROUP BY "Make"
ORDER BY vehicles DESC, "Make" ASC
LIMIT 5;

-- E3: BEV share by county, model year 2022
SELECT "County",
       COUNT(*) AS total,
       ROUND(100.0 * COUNT(*) FILTER (WHERE "Electric Vehicle Type" LIKE 'Battery%')
             / COUNT(*), 1) AS bev_pct
FROM read_parquet('data/processed/ev_clean.parquet')
WHERE "Model Year" = 2022
GROUP BY "County"
ORDER BY bev_pct DESC, "County" ASC;

