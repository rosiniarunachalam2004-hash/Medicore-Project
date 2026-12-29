
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Dataset path
if (BASE_DIR / "diabetic_data.csv").exists():
    DATA_PATH = BASE_DIR / "diabetic_data.csv"
elif (BASE_DIR / "dataset" / "diabetic_data.csv").exists():
    DATA_PATH = BASE_DIR / "dataset" / "diabetic_data.csv"
else:
    print("Dataset file not found!")
    print("Please check the dataset location.")
    exit()

# Output folder
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully")
print("Original Shape:", df.shape)

# Replace ? with missing values
df.replace("?", pd.NA, inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Handle missing values
for column in df.columns:
    if df[column].dtype == "object":
        df[column] = df[column].fillna("Unknown")

# Check missing values
print("Missing values:", df.isnull().sum().sum())

# Save cleaned dataset
df.to_csv(OUTPUT_DIR / "cleaned_data.csv", index=False)

print("Cleaned Shape:", df.shape)
print("Data cleaning completed successfully!")
