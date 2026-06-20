CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_silver.encounters`
PARTITION BY DATE(admit_datetime)
CLUSTER BY patient_id, department_id AS
SELECT DISTINCT
  encounter_id,
  patient_id,
  provider_id,
  department_id,
  encounter_type,
  TIMESTAMP(admit_datetime) AS admit_datetime,
  TIMESTAMP(discharge_datetime) AS discharge_datetime,
  discharge_status,
  TIMESTAMP_DIFF(TIMESTAMP(discharge_datetime), TIMESTAMP(admit_datetime), HOUR) AS length_of_stay_hours
FROM `calcium-petal-500016-c8.healthcare_bronze.raw_encounters`
WHERE encounter_id IS NOT NULL
  AND patient_id IS NOT NULL
  AND TIMESTAMP(discharge_datetime) >= TIMESTAMP(admit_datetime);
