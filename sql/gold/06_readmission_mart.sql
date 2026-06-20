CREATE OR REPLACE TABLE
`calcium-petal-500016-c8.healthcare_gold.readmission_mart`
AS

WITH encounter_sequence AS (
SELECT
    patient_id,
    encounter_id,
    admit_datetime,
    LEAD(admit_datetime)
      OVER (
        PARTITION BY patient_id
        ORDER BY admit_datetime
      ) AS next_admission
FROM
`calcium-petal-500016-c8.healthcare_silver.encounters`
)

SELECT
patient_id,
encounter_id,
admit_datetime,
next_admission,

TIMESTAMP_DIFF(
    next_admission,
    admit_datetime,
    DAY
) AS days_until_next_visit,

CASE
    WHEN TIMESTAMP_DIFF(
        next_admission,
        admit_datetime,
        DAY
    ) <= 30
    THEN 1
    ELSE 0
END AS readmitted_within_30_days

FROM encounter_sequence;
