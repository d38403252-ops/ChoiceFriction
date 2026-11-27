import pandas as pd

# File paths
DATA_PATH = "data/raw"

# Load datasets
participants = pd.read_csv(f"{DATA_PATH}/participants_300.csv")
decisions = pd.read_csv(f"{DATA_PATH}/decisions_synthetic.csv")
options = pd.read_csv(f"{DATA_PATH}/decision_options_synthetic.csv")

datasets = {
    "Participants": participants,
    "Decisions": decisions,
    "Decision Options": options
}

# ============================================================
# DATA QUALITY CHECK
# ============================================================

print("=" * 60)
print("CHOICEFriction - DATA QUALITY CHECK")
print("=" * 60)

for name, df in datasets.items():

    print(f"\n\nDATASET: {name}")
    print("-" * 60)

    # 1. Dataset dimensions
    print("\n1. Dataset Shape")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # 2. Missing values
    print("\n2. Missing Values")
    missing_values = df.isnull().sum()

    print(missing_values[missing_values > 0])

    if missing_values.sum() == 0:
        print("No missing values found.")

    print("Total missing values:", missing_values.sum())

    # 3. Duplicate records
    print("\n3. Duplicate Rows")
    duplicate_count = df.duplicated().sum()
    print("Total duplicate rows:", duplicate_count)

    # 4. Data types
    print("\n4. Data Types")
    print(df.dtypes)

    # 5. Unique values
    print("\n5. Unique Values Per Column")

    for column in df.columns:
        print(f"{column}: {df[column].nunique()} unique values")

    # 6. Statistical summary
    print("\n6. Statistical Summary")
    print(df.describe(include="all").T)

print("\n" + "=" * 60)
print("DATA QUALITY CHECK COMPLETED")
print("=" * 60)