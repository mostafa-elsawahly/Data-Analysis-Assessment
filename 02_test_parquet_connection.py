
import requests
import duckdb

# GitHub repository
OWNER = "nhahub"
REPO = "NHA-5-105"
BRANCH = "main"

FILE_PATH = (
    "datasets/2022/Accessions/"
    "accessions_202201_4.parquet"
)

# Build direct download URL
url = (
    f"https://raw.githubusercontent.com/"
    f"{OWNER}/{REPO}/{BRANCH}/{FILE_PATH}"
)

print("Testing GitHub connection...")

# Check file response
response = requests.get(
    url,
    headers={"Range": "bytes=0-7"},
    stream=True,
    timeout=30
)

print("HTTP Status:", response.status_code)
print("Content Type:", response.headers.get("Content-Type"))
print("Accept Ranges:", response.headers.get("Accept-Ranges"))

# Check Parquet file signature
first_bytes = response.raw.read(8)
response.close()

print("First bytes:", first_bytes)

if first_bytes.startswith(b"PAR1"):
    print("File format: Valid Parquet signature")
elif b"git-lfs.github.com" in first_bytes:
    print("File format: Git LFS pointer detected")
else:
    print("File format: Unknown or unexpected response")

# Test DuckDB
print("\nTesting DuckDB...")

con = duckdb.connect()

con.execute("INSTALL httpfs")
con.execute("LOAD httpfs")

try:
    schema = con.execute(
        f"DESCRIBE SELECT * FROM read_parquet('{url}')"
    ).df()

    print("\nColumns:")
    print(schema)

    row_count = con.execute(
        f"SELECT COUNT(*) FROM read_parquet('{url}')"
    ).fetchone()[0]

    print("\nTotal Rows:", row_count)

except Exception as error:
    print("\nDuckDB Error:", error)

finally:
    con.close()
