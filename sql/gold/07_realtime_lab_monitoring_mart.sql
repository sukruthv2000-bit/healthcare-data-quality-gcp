CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_gold.realtime_lab_monitoring_mart` AS
SELECT
  test_name,
  result_status,
  DATE(event_timestamp) AS event_date,
  TIMESTAMP_TRUNC(event_timestamp, HOUR) AS event_hour,
  COUNT(*) AS total_results,
  AVG(TIMESTAMP_DIFF(resulted_at, ordered_at, MINUTE)) AS avg_turnaround_minutes,
  COUNTIF(result_status = 'CRITICAL') AS critical_results,
  COUNTIF(result_status = 'HIGH') AS high_results,
  COUNTIF(result_status = 'LOW') AS low_results,
  MAX(event_timestamp) AS latest_event_timestamp
FROM `calcium-petal-500016-c8.healthcare_bronze.streaming_lab_results`
GROUP BY
  test_name,
  result_status,
  event_date,
  event_hour;
