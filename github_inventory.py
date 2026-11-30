
import requests

OWNER = "nhahub"
REPO = "NHA-5-105"

# Get repository information
repo_url = f"https://api.github.com/repos/{OWNER}/{REPO}"

response = requests.get(repo_url, timeout=30)
response.raise_for_status()

default_branch = response.json()["default_branch"]

print("Default branch:", default_branch)

# Get all repository files
tree_url = (
    f"https://api.github.com/repos/{OWNER}/{REPO}"
    f"/git/trees/{default_branch}?recursive=1"
)

response = requests.get(tree_url, timeout=60)
response.raise_for_status()

tree = response.json()["tree"]

parquet_files = [
    item for item in tree
    if item["path"].lower().endswith(".parquet")
]

print("\nTotal Parquet files:", len(parquet_files))

for file in parquet_files:
    print(
        file["path"],
        f"{file['size'] / (1024**2):.2f} MB"
    )
