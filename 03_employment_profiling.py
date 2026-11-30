
import requests
import duckdb
import pandas as pd
from pathlib import Path

# =====================================
# CONFIGURATION
# =====================================

OWNER = "mostafa-elsawahly"
REPO = "Data-Analysis-Assessment"
BRANCH = "main"

DATASET_PATH = "datasets/2022/Employment"

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

# =====================================
# 1. GET EMPLOYMENT FILES FROM GITHUB
# =====================================

api_url = (
    f"https://api.github.com/repos/"
    f"{OWNER}/{REPO}/git/trees/{BRANCH}?recursive=1"
)

response = requests.get(api_url, timeout=60)
response.raise_for_status()

tree = response.json()["tree"]

files = [
    item["path"]
    for item in tree
    if item["path"].lower().startswith(DATASET_PATH.lower() + "/")
    and item["path"].endswith(".parquet")
]

if not files:
    raise RuntimeError("No Employment Parquet files found!")

files.sort()

print(f"Found {len(files)} Employment files.")
print("Selected file:", files[0])

# =====================================
# 2. CONNECT TO DUCKDB
# =====================================

con = duckdb.connect()

con.execute("INSTALL httpfs")
con.execute("LOAD httpfs")

file_url = (
    f"https://raw.githubusercontent.com/"
    f"{OWNER}/{REPO}/{BRANCH}/{files[0]}"
)

# =====================================
# 3. READ SCHEMA
# =====================================

schema = con.execute(
    "DESCRIBE SELECT * FROM read_parquet(?)",
    [file_url]
).fetchdf()

columns = schema["column_name"].tolist()

# =====================================
# 4. BUILD DATA QUALITY PROFILE
# =====================================

expressions = ["COUNT(*) AS total_rows"]

for i, col in enumerate(columns):
    safe_col = '"' + col.replace('"', '""') + '"'

    expressions.append(
        f'COUNT(*) FILTER (WHERE {safe_col} IS NULL) AS null_{i}'
    )

    expressions.append(
        f'APPROX_COUNT_DISTINCT({safe_col}) AS distinct_{i}'
    )

    col_type = str(schema.iloc[i]["column_type"]).upper()

    if "VARCHAR" in col_type or "STRING" in col_type:
        expressions.append(
            f"""COUNT(*) FILTER (
                WHERE TRIM({safe_col}) = ''
            ) AS blank_{i}"""
        )

query = f"""
SELECT {", ".join(expressions)}
FROM read_parquet(?)
"""

result = con.execute(query, [file_url]).fetchdf().iloc[0]

total_rows = int(result["total_rows"])

# =====================================
# 5. CREATE PROFILE REPORT
# =====================================

profile = []

for i, row in schema.iterrows():
    col = row["column_name"]
    nulls = int(result[f"null_{i}"])
    distinct = int(result[f"distinct_{i}"])

    blank_key = f"blank_{i}"
    blanks = int(result[blank_key]) if blank_key in result.index else 0

    profile.append({
        "column": col,
        "data_type": row["column_type"],
        "total_rows": total_rows,
        "null_count": nulls,
        "null_percentage": round(nulls / total_rows * 100, 2),
        "blank_count": blanks,
        "approx_distinct_values": distinct
    })

profile_df = pd.DataFrame(profile)

output = REPORT_DIR / "employment_profile_sample.csv"
profile_df.to_csv(output, index=False)

print("\nProfiling completed!")
print("Total rows:", total_rows)
print("Total columns:", len(columns))
print("Report saved to:", output)

print("\nTop columns by missing percentage:")
print(
    profile_df.sort_values(
        "null_percentage", ascending=False
    ).head(10).to_string(index=False)
)

con.close()
