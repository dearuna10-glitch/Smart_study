from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).resolve().parent / "dataset" / "student_data.csv"

if not CSV_PATH.exists():
    raise SystemExit(f"Dataset not found. Put your CSV here: {CSV_PATH}")

df = pd.read_csv(CSV_PATH)

print(df.head())
print(df.shape)
print(df.columns)
