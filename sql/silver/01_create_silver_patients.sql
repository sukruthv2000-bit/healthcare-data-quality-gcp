CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_silver.patients` AS
SELECT DISTINCT
  patient_id,
  first_name,
  last_name,
  gender,
  DATE(date_of_birth) AS date_of_birth,
  DATE_DIFF(CURRENT_DATE(), DATE(date_of_birth), YEAR) AS age,
  city,
  state,
  insurance_type,
  TIMESTAMP(created_at) AS created_at
FROM `calcium-petal-500016-c8.healthcare_bronze.raw_patients`
WHERE patient_id IS NOT NULL;
