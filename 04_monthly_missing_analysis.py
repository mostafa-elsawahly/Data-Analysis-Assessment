import pandas as pd

csv_path = r"E:\step one\reports\profiling\employment_2022_profile.csv"

# Read the CSV
df = pd.read_csv(csv_path)
df.head(10)

