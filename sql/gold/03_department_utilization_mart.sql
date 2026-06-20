CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_gold.department_utilization_mart` AS
SELECT
  department_id,
  encounter_type,
  DATE(admit_datetime) AS admit_date,
  COUNT(*) AS total_encounters,
  COUNT(DISTINCT patient_id) AS unique_patients,
  AVG(length_of_stay_hours) AS avg_length_of_stay_hours,
  COUNTIF(discharge_status = 'Expired') AS expired_count,
  COUNTIF(discharge_status = 'Transferred') AS transferred_count
FROM `calcium-petal-500016-c8.healthcare_silver.encounters`
GROUP BY department_id, encounter_type, admit_date;
