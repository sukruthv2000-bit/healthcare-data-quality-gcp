from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "data" / "raw"

def profile_file(file_path: Path):
    df = pd.read_csv(file_path)

    print("\n" + "=" * 80)
    print(f"File: {file_path.name}")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print("\nColumns:")
    print(df.dtypes)
    print("\nNull counts:")
    print(df.isnull().sum())
    print("\nDuplicate rows:")
    print(df.duplicated().sum())

def main():
    for file_path in sorted(RAW_DIR.glob("*.csv")):
        profile_file(file_path)

if __name__ == "__main__":
    main()
