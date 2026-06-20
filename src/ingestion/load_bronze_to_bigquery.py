from google.cloud import bigquery

PROJECT_ID = "calcium-petal-500016-c8"
BUCKET_NAME = "healthcare-data-lake-sukruth-2026"
BRONZE_DATASET = "healthcare_bronze"

TABLES = [
    "patients",
    "departments",
    "providers",
    "encounters",
    "diagnoses",
    "lab_orders",
    "lab_results",
    "claims",
]


def load_csv_to_bigquery(table_name: str):
    client = bigquery.Client(project=PROJECT_ID)

    table_id = f"{PROJECT_ID}.{BRONZE_DATASET}.raw_{table_name}"
    uri = f"gs://{BUCKET_NAME}/bronze/{table_name}.csv"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    print(f"Loading {uri} into {table_id}")

    load_job = client.load_table_from_uri(
        uri,
        table_id,
        job_config=job_config,
    )

    load_job.result()

    table = client.get_table(table_id)
    print(f"Loaded {table.num_rows:,} rows into {table_id}")


def main():
    for table_name in TABLES:
        load_csv_to_bigquery(table_name)


if __name__ == "__main__":
    main()

