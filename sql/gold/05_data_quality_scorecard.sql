CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_gold.data_quality_scorecard` AS

WITH patient_checks AS (
  SELECT
    'patients' AS table_name,
    COUNT(*) AS total_records,
    COUNTIF(patient_id IS NULL) AS null_key_records,
    COUNT(*) - COUNT(DISTINCT patient_id) AS duplicate_records
  FROM `calcium-petal-500016-c8.healthcare_silver.patients`
),

encounter_checks AS (
  SELECT
    'encounters' AS table_name,
    COUNT(*) AS total_records,
    COUNTIF(encounter_id IS NULL) AS null_key_records,
    COUNT(*) - COUNT(DISTINCT encounter_id) AS duplicate_records
  FROM `calcium-petal-500016-c8.healthcare_silver.encounters`
),

claim_checks AS (
  SELECT
    'claims' AS table_name,
    COUNT(*) AS total_records,
    COUNTIF(claim_id IS NULL) AS null_key_records,
    COUNT(*) - COUNT(DISTINCT claim_id) AS duplicate_records
  FROM `calcium-petal-500016-c8.healthcare_silver.claims`
)

SELECT * FROM patient_checks
UNION ALL
SELECT * FROM encounter_checks
UNION ALL
SELECT * FROM claim_checks;
