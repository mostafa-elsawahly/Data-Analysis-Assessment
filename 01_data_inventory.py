
import requests
import duckdb
import pandas as pd
from pathlib import Path
from collections import defaultdict

# ==========================================
# 1. CONFIGURATION
# ==========================================

OWNER = "mostafa-elsawahly"
REPO = "Data-Analysis-Assessment"
BRANCH = "main"
REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

DATASETS = ["Employment", "Accessions", "Separations"]

# ==========================================
# 2. GET FILES FROM GITHUB
# ==========================================

print("Connecting to GitHub...")

tree_url = (
    f"https://api.github.com/repos/{OWNER}/{REPO}"
    f"/git/trees/{BRANCH}?recursive=1"
)

response = requests.get(tree_url, timeout=60)
response.raise_for_status()

tree = response.json()["tree"]

parquet_files = [
    item for item in tree
    if item["path"].lower().endswith(".parquet")
]

print("Total Parquet files:", len(parquet_files))

# ==========================================
# 3. INITIALIZE DUCKDB
# ==========================================

con = duckdb.connect()

con.execute("INSTALL httpfs")
con.execute("LOAD httpfs")

# ==========================================
# 4. INSPECT FILE METADATA
# ==========================================

files_report = []
columns_report = []
errors_report = []

for index, file in enumerate(parquet_files, start=1):

    path = file["path"]
    size_mb = file.get("size", 0) / (1024 ** 2)

    # Determine dataset from folder name
    dataset = next(
        (name for name in DATASETS if f"/{name}/" in path),
        "Unknown"
    )

    url = (
        f"https://raw.githubusercontent.com/"
        f"{OWNER}/{REPO}/{BRANCH}/{path}"
    )

    print(f"[{index}/{len(parquet_files)}] {path}")

    try:

        # Read Parquet metadata
        escaped_url = url.replace("'", "''")

        metadata = con.execute(
            f"""
            SELECT *
            FROM parquet_file_metadata('{escaped_url}')
            """
        ).df()

        row_count = int(metadata.iloc[0]["num_rows"])

        # Read schema without loading all records
        schema = con.execute(
            f"""
            DESCRIBE
            SELECT * FROM read_parquet('{escaped_url}')
            """
        ).df()

        files_report.append({
            "dataset": dataset,
            "file_name": path.split("/")[-1],
            "file_path": path,
            "year": int(path.split("/")[1]),
            "month": int(path.split("_")[1][-2:]),
            "file_size_mb": round(size_mb, 2),
            "row_count": row_count,
            "column_count": len(schema),
            "status": "Success"
        })

        for _, col in schema.iterrows():

            columns_report.append({
                "dataset": dataset,
                "file_name": path.split("/")[-1],
                "column_name": col["column_name"],
                "data_type": col["column_type"],
                "nullable": col["null"]
            })

    except Exception as error:

        print("ERROR:", error)

        errors_report.append({
            "dataset": dataset,
            "file_path": path,
            "error": str(error)
        })

# ==========================================
# 5. CREATE DATAFRAMES
# ==========================================

files_df = pd.DataFrame(files_report)
columns_df = pd.DataFrame(columns_report)
errors_df = pd.DataFrame(errors_report)

# ==========================================
# 6. DATASET SUMMARY
# ==========================================

if not files_df.empty:

    summary_df = (
        files_df.groupby("dataset")
        .agg(
            number_of_files=("file_name", "count"),
            total_rows=("row_count", "sum"),
            total_size_mb=("file_size_mb", "sum"),
            average_rows_per_file=("row_count", "mean")
        )
        .reset_index()
    )

    summary_df["average_rows_per_file"] = (
        summary_df["average_rows_per_file"].round(0)
    )

else:
    summary_df = pd.DataFrame()

# ==========================================
# 7. EXPORT REPORTS
# ==========================================

files_df.to_csv(
    REPORT_DIR / "file_inventory.csv",
    index=False
)

columns_df.to_csv(
    REPORT_DIR / "column_inventory.csv",
    index=False
)

summary_df.to_csv(
    REPORT_DIR / "dataset_summary.csv",
    index=False
)

errors_df.to_csv(
    REPORT_DIR / "inventory_errors.csv",
    index=False
)

# ==========================================
# 8. FINAL RESULTS
# ==========================================

print("\n" + "=" * 50)
print("DATA INVENTORY COMPLETED")
print("=" * 50)

print("\nDataset Summary:")
print(summary_df.to_string(index=False))

print("\nSuccessfully inspected:", len(files_df))
print("Failed files:", len(errors_df))

con.close()
