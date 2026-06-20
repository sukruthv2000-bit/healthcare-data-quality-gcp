CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_silver.claims` 
PARTITION BY submitted_date
CLUSTER BY claim_status AS
SELECT DISTINCT
  claim_id,
  encounter_id,
  patient_id,
  SAFE_CAST(claim_amount AS FLOAT64) AS claim_amount,
  SAFE_CAST(paid_amount AS FLOAT64) AS paid_amount,
  SAFE_DIVIDE(SAFE_CAST(paid_amount AS FLOAT64), SAFE_CAST(claim_amount AS FLOAT64)) AS paid_ratio,
  claim_status,
  DATE(submitted_date) AS submitted_date
FROM `calcium-petal-500016-c8.healthcare_bronze.raw_claims`
WHERE claim_id IS NOT NULL
  AND SAFE_CAST(claim_amount AS FLOAT64) >= 0;
