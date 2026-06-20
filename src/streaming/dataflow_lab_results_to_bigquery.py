import json
from datetime import datetime, timezone

import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions


PROJECT_ID = "calcium-petal-500016-c8"
SUBSCRIPTION = f"projects/{PROJECT_ID}/subscriptions/lab-result-events-dataflow-sub"
BQ_TABLE = f"{PROJECT_ID}:healthcare_bronze.streaming_lab_results"


TABLE_SCHEMA = {
    "fields": [
        {"name": "lab_result_id", "type": "STRING", "mode": "NULLABLE"},
        {"name": "lab_order_id", "type": "STRING", "mode": "NULLABLE"},
        {"name": "encounter_id", "type": "STRING", "mode": "NULLABLE"},
        {"name": "patient_id", "type": "STRING", "mode": "NULLABLE"},
        {"name": "test_name", "type": "STRING", "mode": "NULLABLE"},
        {"name": "ordered_at", "type": "TIMESTAMP", "mode": "NULLABLE"},
        {"name": "resulted_at", "type": "TIMESTAMP", "mode": "NULLABLE"},
        {"name": "result_value", "type": "FLOAT", "mode": "NULLABLE"},
        {"name": "result_status", "type": "STRING", "mode": "NULLABLE"},
        {"name": "event_timestamp", "type": "TIMESTAMP", "mode": "NULLABLE"},
        {"name": "ingestion_timestamp", "type": "TIMESTAMP", "mode": "NULLABLE"},
    ]
}


class ParseLabResultEvent(beam.DoFn):
    def process(self, message):
        record = json.loads(message.decode("utf-8"))

        yield {
            "lab_result_id": record.get("lab_result_id"),
            "lab_order_id": record.get("lab_order_id"),
            "encounter_id": record.get("encounter_id"),
            "patient_id": record.get("patient_id"),
            "test_name": record.get("test_name"),
            "ordered_at": record.get("ordered_at"),
            "resulted_at": record.get("resulted_at"),
            "result_value": float(record.get("result_value", 0)),
            "result_status": record.get("result_status"),
            "event_timestamp": record.get("event_timestamp"),
            "ingestion_timestamp": datetime.now(timezone.utc).isoformat(),
        }


def run():
    import sys

    options = PipelineOptions(
        sys.argv[1:],
        streaming=True,
        save_main_session=True,
    )

    with beam.Pipeline(options=options) as pipeline:
        (
            pipeline
            | "Read from PubSub" >> beam.io.ReadFromPubSub(
                subscription=SUBSCRIPTION
            )
            | "Parse JSON Events" >> beam.ParDo(ParseLabResultEvent())
            | "Write to BigQuery" >> beam.io.WriteToBigQuery(
                BQ_TABLE,
                schema=TABLE_SCHEMA,
                write_disposition=beam.io.BigQueryDisposition.WRITE_APPEND,
                create_disposition=beam.io.BigQueryDisposition.CREATE_NEVER,
            )
        )
if __name__ == "__main__":
    run()
