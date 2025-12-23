import pandas as pd
from pathlib import Path
import json

BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "config.json") as f:
    config = json.load(f)

input_folder = BASE_DIR / "input"
csv_files = list(input_folder.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in input folder.")

dataframes = []

for file in csv_files:
    df = pd.read_csv(file)
    dataframes.append(df)

combined_df = pd.concat(dataframes, ignore_index=True)

combined_df["rep"] = combined_df["rep"].str.title()
combined_df["region"] = combined_df["region"].str.title()
combined_df["date"] = pd.to_datetime(combined_df["date"])

summary = (
    combined_df
    .groupby(config["group_by"], as_index=False)
    .agg(
        Total_Sales=(config["amount_column"], "sum"),
        Start_Date=(config["date_column"], "min"),
        End_Date=(config["date_column"], "max")
    )
)

output_folder = BASE_DIR / "output"
output_folder.mkdir(exist_ok=True)

output_path = output_folder / config["output_file"]

summary.to_excel(output_path, index=False)

print(f"Report created: {output_path}")
