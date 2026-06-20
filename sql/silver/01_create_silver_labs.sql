CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_silver.lab_results`
PARTITION BY DATE(ordered_at)
CLUSTER BY patient_id, test_name AS
SELECT DISTINCT
  r.lab_result_id,
  r.lab_order_id,
  r.encounter_id,
  r.patient_id,
  o.test_name,
  TIMESTAMP(o.ordered_at) AS ordered_at,
  TIMESTAMP(r.resulted_at) AS resulted_at,
  TIMESTAMP_DIFF(TIMESTAMP(r.resulted_at), TIMESTAMP(o.ordered_at), HOUR) AS turnaround_time_hours,
  SAFE_CAST(r.result_value AS FLOAT64) AS result_value,
  r.result_status
FROM `calcium-petal-500016-c8.healthcare_bronze.raw_lab_results` r
JOIN `calcium-petal-500016-c8.healthcare_bronze.raw_lab_orders` o
  ON r.lab_order_id = o.lab_order_id
WHERE r.lab_result_id IS NOT NULL
  AND TIMESTAMP(r.resulted_at) >= TIMESTAMP(o.ordered_at);
