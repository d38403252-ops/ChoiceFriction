import pandas as pd
from pathlib import Path

# ============================================================
# CHOICEFRICTION - DATA CLEANING
# ============================================================

# Automatically locate the main project folder
PROJECT_PATH = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_PATH / "data" / "raw"
CLEANED_PATH = PROJECT_PATH / "data" / "cleaned"

# Create cleaned folder if it does not exist
CLEANED_PATH.mkdir(parents=True, exist_ok=True)

# Load raw datasets
participants = pd.read_csv(RAW_PATH / "participants_300.csv")
decisions = pd.read_csv(RAW_PATH / "decisions_synthetic.csv")
options = pd.read_csv(RAW_PATH / "decision_options_synthetic.csv")

print("=" * 60)
print("CHOICEFriction - DATA CLEANING")
print("=" * 60)

# ------------------------------------------------------------
# 1. REMOVE DUPLICATES
# ------------------------------------------------------------

participants = participants.drop_duplicates().copy()
decisions = decisions.drop_duplicates().copy()
options = options.drop_duplicates().copy()

# ------------------------------------------------------------
# 2. CLEAN TEXT COLUMNS
# ------------------------------------------------------------

for df in [participants, decisions, options]:

    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:
        df[column] = df[column].str.strip()

# ------------------------------------------------------------
# 3. CONVERT DATE COLUMN
# ------------------------------------------------------------

decisions["Decision_Date"] = pd.to_datetime(
    decisions["Decision_Date"],
    errors="coerce"
)

# ------------------------------------------------------------
# 4. CHECK MISSING VALUES
# ------------------------------------------------------------

print("\nMISSING VALUES AFTER CLEANING")

print("\nParticipants:")
print(participants.isnull().sum())

print("\nDecisions:")
print(decisions.isnull().sum())

print("\nDecision Options:")
print(options.isnull().sum())

# Do not replace missing Final_Choice values.
# They may belong to decisions that were not completed.

# ------------------------------------------------------------
# 5. VALIDATE PARTICIPANT IDs
# ------------------------------------------------------------

valid_participant_ids = set(participants["Participant_ID"])

invalid_participant_records = decisions[
    ~decisions["Participant_ID"].isin(valid_participant_ids)
]

print("\nInvalid Participant IDs:")
print(len(invalid_participant_records))

# ------------------------------------------------------------
# 6. VALIDATE DECISION IDs
# ------------------------------------------------------------

valid_decision_ids = set(decisions["Decision_ID"])

invalid_decision_records = options[
    ~options["Decision_ID"].isin(valid_decision_ids)
]

print("\nInvalid Decision IDs in Options:")
print(len(invalid_decision_records))

# ------------------------------------------------------------
# 7. CHECK OPTION COUNTS
# ------------------------------------------------------------

actual_option_counts = options.groupby("Decision_ID").size()

expected_option_counts = decisions.set_index(
    "Decision_ID"
)["Number_Of_Options"]

option_count_check = pd.DataFrame({
    "Expected_Options": expected_option_counts,
    "Actual_Options": actual_option_counts
})

option_count_check["Match"] = (
    option_count_check["Expected_Options"]
    == option_count_check["Actual_Options"]
)

print("\nOption Count Validation:")
print("Matching decisions:", option_count_check["Match"].sum())
print("Mismatched decisions:", (~option_count_check["Match"]).sum())

# ------------------------------------------------------------
# 8. SAVE CLEANED DATASETS
# ------------------------------------------------------------

participants.to_csv(
    CLEANED_PATH / "participants_cleaned.csv",
    index=False
)

decisions.to_csv(
    CLEANED_PATH / "decisions_cleaned.csv",
    index=False
)

options.to_csv(
    CLEANED_PATH / "decision_options_cleaned.csv",
    index=False
)

option_count_check.to_csv(
    CLEANED_PATH / "option_count_validation.csv"
)

# ------------------------------------------------------------
# 9. FINAL SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("CLEANING SUMMARY")
print("=" * 60)

print("Participants:", len(participants))
print("Decisions:", len(decisions))
print("Decision Options:", len(options))

print("\nCleaned files saved successfully!")
print("Location:", CLEANED_PATH)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED")
print("=" * 60)