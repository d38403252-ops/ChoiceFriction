# ============================================================
# ChoiceFriction - Data Validation
# ============================================================

import pandas as pd
import os

# Project data folder
DATA_PATH = "data/raw"

# Dataset files
participants_file = os.path.join(DATA_PATH, "participants_300.csv")
decisions_file = os.path.join(DATA_PATH, "decisions_synthetic.csv")
options_file = os.path.join(DATA_PATH, "decision_options_synthetic.csv")

# Load datasets
participants = pd.read_csv(participants_file)
decisions = pd.read_csv(decisions_file)
options = pd.read_csv(options_file)

# Display dataset information
print("=" * 60)
print("CHOICEFriction - DATA VALIDATION")
print("=" * 60)

print("\n1. PARTICIPANTS DATASET")
print("-" * 40)

print("Rows:", participants.shape[0])
print("Columns:", participants.shape[1])
print("\nColumn Names:")
print(participants.columns.tolist())

print("\nFirst 5 Records:")
print(participants.head())

print("\n2. DECISIONS DATASET")
print("-" * 40)

print("Rows:", decisions.shape[0])
print("Columns:", decisions.shape[1])
print("\nColumn Names:")
print(decisions.columns.tolist())

print("\nFirst 5 Records:")
print(decisions.head())

print("\n3. DECISION OPTIONS DATASET")
print("-" * 40)

print("Rows:", options.shape[0])
print("Columns:", options.shape[1])
print("\nColumn Names:")
print(options.columns.tolist())

print("\nFirst 5 Records:")
print(options.head())

print("\n" + "=" * 60)
print("DATA VALIDATION COMPLETED")
print("=" * 60)