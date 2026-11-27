# ============================================================
# CHOICEFRICTION - EXPLORATORY DATA ANALYSIS
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

PROJECT_PATH = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_PATH / "data" / "cleaned"
CHART_PATH = PROJECT_PATH / "reports" / "eda_charts"

CHART_PATH.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD DATA
# ------------------------------------------------------------

participants = pd.read_csv(DATA_PATH / "participants_cleaned.csv")

decisions = pd.read_csv(DATA_PATH / "decisions_cleaned.csv")

options = pd.read_csv(DATA_PATH / "decision_options_cleaned.csv")

# ------------------------------------------------------------
# 3. SETTINGS
# ------------------------------------------------------------

sns.set_theme(style="whitegrid")

print("=" * 60)
print("CHOICEFriction - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ------------------------------------------------------------
# 4. GENERAL INFORMATION
# ------------------------------------------------------------

print("\n1. DATASET INFORMATION")

print("\nParticipants:", len(participants))
print("Decisions:", len(decisions))
print("Decision Options:", len(options))

# ------------------------------------------------------------
# 5. DESCRIPTIVE STATISTICS
# ------------------------------------------------------------

print("\n2. DECISION DURATION STATISTICS")

print(decisions["Duration_Minutes"].describe())

print("\n3. NUMBER OF OPTIONS STATISTICS")

print(decisions["Number_Of_Options"].describe())

print("\n4. SATISFACTION STATISTICS")

print(decisions["Satisfaction_Rating"].describe())

# ------------------------------------------------------------
# CHART 1: DECISION CATEGORY DISTRIBUTION
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.countplot(
    data=decisions,
    x="Decision_Category",
    order=decisions["Decision_Category"].value_counts().index
)

plt.title("Decision Distribution by Category")
plt.xlabel("Decision Category")
plt.ylabel("Number of Decisions")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(CHART_PATH / "01_decision_categories.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 2: DECISION DURATION DISTRIBUTION
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    data=decisions,
    x="Duration_Minutes",
    bins=30,
    kde=True
)

plt.title("Distribution of Decision Duration")
plt.xlabel("Decision Duration (Minutes)")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(CHART_PATH / "02_decision_duration.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 3: NUMBER OF OPTIONS
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.countplot(
    data=decisions,
    x="Number_Of_Options"
)

plt.title("Number of Options per Decision")
plt.xlabel("Number of Options")
plt.ylabel("Number of Decisions")

plt.tight_layout()

plt.savefig(CHART_PATH / "03_number_of_options.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 4: POSTPONED DECISIONS
# ------------------------------------------------------------

plt.figure(figsize=(8, 6))

sns.countplot(
    data=decisions,
    x="Postponed"
)

plt.title("Postponed vs Non-Postponed Decisions")
plt.xlabel("Postponed")
plt.ylabel("Number of Decisions")

plt.tight_layout()

plt.savefig(CHART_PATH / "04_postponed_decisions.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 5: DECISION CHANGES
# ------------------------------------------------------------

plt.figure(figsize=(8, 6))

sns.countplot(
    data=decisions,
    x="Changed_Decision"
)

plt.title("Decisions Changed vs Not Changed")
plt.xlabel("Changed Decision")
plt.ylabel("Number of Decisions")

plt.tight_layout()

plt.savefig(CHART_PATH / "05_changed_decisions.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 6: SATISFACTION RATING
# ------------------------------------------------------------

plt.figure(figsize=(8, 6))

sns.countplot(
    data=decisions,
    x="Satisfaction_Rating"
)

plt.title("Decision Satisfaction Ratings")
plt.xlabel("Satisfaction Rating (1-5)")
plt.ylabel("Number of Decisions")

plt.tight_layout()

plt.savefig(CHART_PATH / "06_satisfaction_ratings.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 7: OPTIONS VS DECISION DURATION
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=decisions,
    x="Number_Of_Options",
    y="Duration_Minutes",
    alpha=0.5
)

plt.title("Number of Options vs Decision Duration")
plt.xlabel("Number of Options")
plt.ylabel("Decision Duration (Minutes)")

plt.tight_layout()

plt.savefig(CHART_PATH / "07_options_vs_duration.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# CHART 8: DURATION BY DECISION CATEGORY
# ------------------------------------------------------------

plt.figure(figsize=(12, 6))

sns.boxplot(
    data=decisions,
    x="Decision_Category",
    y="Duration_Minutes"
)

plt.title("Decision Duration by Category")
plt.xlabel("Decision Category")
plt.ylabel("Duration (Minutes)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(CHART_PATH / "08_duration_by_category.png", dpi=300)

plt.show()

# ------------------------------------------------------------
# 9. CATEGORY SUMMARY
# ------------------------------------------------------------

print("\n5. CATEGORY SUMMARY")

category_summary = decisions.groupby(
    "Decision_Category"
).agg(
    Total_Decisions=("Decision_ID", "count"),
    Average_Duration=("Duration_Minutes", "mean"),
    Median_Duration=("Duration_Minutes", "median"),
    Average_Satisfaction=("Satisfaction_Rating", "mean")
).round(2)

print(category_summary)

category_summary.to_csv(
    PROJECT_PATH / "data" / "processed" / "category_analysis.csv"
)

# ------------------------------------------------------------
# 10. POSTPONEMENT SUMMARY
# ------------------------------------------------------------

print("\n6. POSTPONEMENT SUMMARY")

postponement_summary = decisions.groupby(
    "Postponed"
).agg(
    Total_Decisions=("Decision_ID", "count"),
    Average_Duration=("Duration_Minutes", "mean"),
    Average_Satisfaction=("Satisfaction_Rating", "mean")
).round(2)

print(postponement_summary)

# ------------------------------------------------------------
# 11. SAVE SUMMARY
# ------------------------------------------------------------

postponement_summary.to_csv(
    PROJECT_PATH / "data" / "processed" / "postponement_analysis.csv"
)

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nCharts saved in:")
print(CHART_PATH)

print("\nSummary files saved in:")
print(PROJECT_PATH / "data" / "processed")