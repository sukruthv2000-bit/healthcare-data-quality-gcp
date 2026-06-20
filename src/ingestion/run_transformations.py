from pathlib import Path
import subprocess

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SILVER_DIR = PROJECT_ROOT / "sql" / "silver"
GOLD_DIR = PROJECT_ROOT / "sql" / "gold"


def run_sql_directory(directory):
    sql_files = sorted(directory.glob("*.sql"))

    for sql_file in sql_files:
        print(f"\nRunning {sql_file.name}")

        with open(sql_file, "r") as f:
            query = f.read()

        subprocess.run(
            [
                "bq",
                "query",
                "--use_legacy_sql=false",
                query
            ],
            check=True
        )


if __name__ == "__main__":
    run_sql_directory(SILVER_DIR)
    run_sql_directory(GOLD_DIR)
