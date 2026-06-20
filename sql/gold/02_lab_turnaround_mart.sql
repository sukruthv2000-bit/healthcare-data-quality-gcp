CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_gold.lab_turnaround_mart` AS
SELECT
  test_name,
  result_status,
  DATE(ordered_at) AS order_date,
  COUNT(*) AS total_tests,
  AVG(turnaround_time_hours) AS avg_turnaround_hours,
  APPROX_QUANTILES(turnaround_time_hours, 100)[OFFSET(50)] AS median_turnaround_hours,
  APPROX_QUANTILES(turnaround_time_hours, 100)[OFFSET(90)] AS p90_turnaround_hours,
  COUNTIF(result_status = 'CRITICAL') AS critical_results
FROM `calcium-petal-500016-c8.healthcare_silver.lab_results`
GROUP BY test_name, result_status, order_date;
