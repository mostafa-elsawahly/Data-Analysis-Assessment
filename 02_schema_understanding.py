
import os
import time
import requests
import duckdb
import pandas as pd

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ==========================================
# 1. REPOSITORY CONFIGURATION
# ==========================================

OWNER = "mostafa-elsawahly"
REPO = "Data-Analysis-Assessment"
BRANCH = "main"

API_URL = (
    f"https://api.github.com/repos/{OWNER}/{REPO}"
    f"/git/trees/{BRANCH}?recursive=1"
)

RAW_BASE = (
    f"https://raw.githubusercontent.com/"
    f"{OWNER}/{REPO}/{BRANCH}"
)

os.makedirs("reports", exist_ok=True)

# ==========================================
# 2. GITHUB CONNECTION WITH RETRIES
# ==========================================

session = requests.Session()

retry_strategy = Retry(
    total=5,
    connect=5,
    read=5,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)
session.mount("http://", adapter)

print("Connecting to GitHub repository...")

response = session.get(
    API_URL,
    headers={"User-Agent": "Python-Data-Understanding"},
    timeout=(15, 120)
)

response.raise_for_status()

repo_data = response.json()

if "tree" not in repo_data:
    raise RuntimeError("GitHub response does not contain repository tree.")

# ==========================================
# 3. DISCOVER PARQUET FILES
# ==========================================

parquet_files = [
    item["path"]
    for item in repo_data["tree"]
    if item["path"].lower().endswith(".parquet")
]

print("GitHub connection successful!")
print(f"Repository: {OWNER}/{REPO}")
print(f"Branch: {BRANCH}")
print(f"Parquet files found: {len(parquet_files)}")

if not parquet_files:
    raise RuntimeError(
        "No Parquet files found. Check the branch and repository."
    )

# ==========================================
# 4. CONNECT DUCKDB
# ==========================================

con = duckdb.connect()

con.execute("INSTALL httpfs")
con.execute("LOAD httpfs")

all_columns = []
errors = []

# ==========================================
# 5. INSPECT EACH FILE'S SCHEMA
# ==========================================

for i, path in enumerate(sorted(parquet_files), start=1):

    parts = path.split("/")

    if len(parts) < 4:
        continue

    year = parts[1]
    dataset = parts[2]
    filename = os.path.basename(path)

    try:
        month = filename.split("_")[1][4:6]
    except IndexError:
        month = None

    url = f"{RAW_BASE}/{path}"

    print(
        f"[{i}/{len(parquet_files)}] "
        f"{dataset} | {year}-{month}"
    )

    try:
        escaped_url = url.replace("'", "''")

        schema = con.execute(
            f"DESCRIBE SELECT * FROM read_parquet('{escaped_url}')"
        ).fetchdf()

        for _, column in schema.iterrows():

            all_columns.append({
                "dataset": dataset,
                "year": year,
                "month": month,
                "file": path,
                "column_name": column["column_name"],
                "data_type": column["column_type"]
            })

    except Exception as e:

        print(f"ERROR: {path}")
        print(str(e))

        errors.append({
            "file": path,
            "error": str(e)
        })

# ==========================================
# 6. SAVE FULL SCHEMA
# ==========================================

columns_df = pd.DataFrame(all_columns)

if columns_df.empty:
    raise RuntimeError(
        "No schemas were extracted. Check connection and branch."
    )

columns_df.to_csv(
    "reports/schema_per_file.csv",
    index=False
)

# ==========================================
# 7. COLUMN SUMMARY BY DATASET
# ==========================================

summary = (
    columns_df.groupby(["dataset", "column_name"])
    .agg(
        data_types=(
            "data_type",
            lambda x: ", ".join(sorted(set(x)))
        ),
        files_present=("file", "nunique")
    )
    .reset_index()
)

summary.to_csv(
    "reports/columns_by_dataset.csv",
    index=False
)

# ==========================================
# 8. SCHEMA DIFFERENCES
# ==========================================

expected_files = {
    dataset: len([
        path for path in parquet_files
        if len(path.split("/")) >= 4
        and path.split("/")[2] == dataset
    ])
    for dataset in summary["dataset"].unique()
}

differences = summary[
    summary.apply(
        lambda row: (
            row["files_present"] < expected_files[row["dataset"]]
            or "," in row["data_types"]
        ),
        axis=1
    )
]

differences.to_csv(
    "reports/schema_differences.csv",
    index=False
)

# ==========================================
# 9. SAVE ERRORS
# ==========================================

pd.DataFrame(errors).to_csv(
    "reports/schema_errors.csv",
    index=False
)

# ==========================================
# 10. FINAL SUMMARY
# ==========================================

print("\n========== SCHEMA SUMMARY ==========")

print(
    summary.groupby("dataset")
    .agg(
        total_columns=("column_name", "nunique")
    )
)

print("\nFiles found:", len(parquet_files))
print("Files inspected:", columns_df["file"].nunique())
print("Failed files:", len(errors))
print("Total column observations:", len(columns_df))

print("\nReports saved in the reports folder.")

con.close()
