CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_gold.patient_journey_mart` AS
SELECT
  e.encounter_id,
  e.patient_id,
  p.gender,
  p.age,
  p.insurance_type,
  e.encounter_type,
  e.department_id,
  e.provider_id,
  e.admit_datetime,
  e.discharge_datetime,
  e.length_of_stay_hours,
  e.discharge_status,
  COUNT(l.lab_result_id) AS total_lab_results,
  SUM(c.claim_amount) AS total_claim_amount,
  SUM(c.paid_amount) AS total_paid_amount
FROM `calcium-petal-500016-c8.healthcare_silver.encounters` e
LEFT JOIN `calcium-petal-500016-c8.healthcare_silver.patients` p
  ON e.patient_id = p.patient_id
LEFT JOIN `calcium-petal-500016-c8.healthcare_silver.lab_results` l
  ON e.encounter_id = l.encounter_id
LEFT JOIN `calcium-petal-500016-c8.healthcare_silver.claims` c
  ON e.encounter_id = c.encounter_id
GROUP BY
  e.encounter_id, e.patient_id, p.gender, p.age, p.insurance_type,
  e.encounter_type, e.department_id, e.provider_id,
  e.admit_datetime, e.discharge_datetime, e.length_of_stay_hours,
  e.discharge_status;
