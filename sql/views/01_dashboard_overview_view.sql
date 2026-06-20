CREATE OR REPLACE VIEW `calcium-petal-500016-c8.healthcare_gold.dashboard_overview_view` AS
SELECT
  COUNT(DISTINCT patient_id) AS total_patients,
  COUNT(DISTINCT encounter_id) AS total_encounters,
  ROUND(AVG(length_of_stay_hours), 2) AS avg_length_of_stay_hours,
  ROUND(SUM(total_claim_amount), 2) AS total_claim_amount,
  ROUND(SUM(total_paid_amount), 2) AS total_paid_amount
FROM `calcium-petal-500016-c8.healthcare_gold.patient_journey_mart`;
