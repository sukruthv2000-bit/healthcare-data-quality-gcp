CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_gold.claims_summary_mart` AS
SELECT
  claim_status,
  submitted_date,
  COUNT(*) AS total_claims,
  SUM(claim_amount) AS total_claim_amount,
  SUM(paid_amount) AS total_paid_amount,
  AVG(paid_ratio) AS avg_paid_ratio,
  COUNTIF(claim_status = 'Denied') AS denied_claims,
  COUNTIF(claim_status = 'Approved') AS approved_claims
FROM `calcium-petal-500016-c8.healthcare_silver.claims`
GROUP BY claim_status, submitted_date;
