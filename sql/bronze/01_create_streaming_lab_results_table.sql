CREATE OR REPLACE TABLE `calcium-petal-500016-c8.healthcare_bronze.streaming_lab_results` (
  lab_result_id STRING,
  lab_order_id STRING,
  encounter_id STRING,
  patient_id STRING,
  test_name STRING,
  ordered_at TIMESTAMP,
  resulted_at TIMESTAMP,
  result_value FLOAT64,
  result_status STRING,
  event_timestamp TIMESTAMP,
  ingestion_timestamp TIMESTAMP
)
PARTITION BY DATE(event_timestamp)
CLUSTER BY patient_id, test_name;
