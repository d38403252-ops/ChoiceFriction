import pandas as pd
import numpy as np
from pathlib import Path
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------
# 1. PROJECT PATHS
# ----------------------------------------

PROJECT_PATH = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_PATH / "data" / "cleaned"
OUTPUT_PATH = PROJECT_PATH / "data" / "processed"
CHART_PATH = PROJECT_PATH / "reports" / "statistical_charts"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)
CHART_PATH.mkdir(parents=True, exist_ok=True)

# ----------------------------------------
# 2. LOAD DATA
# ----------------------------------------

decisions = pd.read_csv(
    DATA_PATH / "decisions_cleaned.csv"
)

print("=" * 60)
print("CHOICEFRICTION - STATISTICAL ANALYSIS")
print("=" * 60)

print("\nDataset loaded successfully.")
print("Total decision records:", len(decisions))

# ----------------------------------------
# 3. CORRELATION ANALYSIS
# ----------------------------------------

print("\n3. CORRELATION ANALYSIS")
print("-" * 60)

correlation_data = decisions[
    ["Number_Of_Options", "Duration_Minutes"]
].dropna()

spearman_result = stats.spearmanr(
    correlation_data["Number_Of_Options"],
    correlation_data["Duration_Minutes"]
)

print("Spearman Correlation:", round(spearman_result.statistic, 4))
print("P-value:", round(spearman_result.pvalue, 6))

# ----------------------------------------
# 4. POSTPONEMENT AND DURATION
# ----------------------------------------

print("\n4. POSTPONEMENT VS DURATION")
print("-" * 60)

postponed = decisions[
    decisions["Postponed"] == "Yes"
]["Duration_Minutes"].dropna()

not_postponed = decisions[
    decisions["Postponed"] == "No"
]["Duration_Minutes"].dropna()

print("Postponed decisions:", len(postponed))
print("Non-postponed decisions:", len(not_postponed))

print("\nPostponed average duration:",
      round(postponed.mean(), 2))

print("Non-postponed average duration:",
      round(not_postponed.mean(), 2))

mannwhitney_result = stats.mannwhitneyu(
    postponed,
    not_postponed,
    alternative="two-sided"
)

print("Mann-Whitney U statistic:",
      round(mannwhitney_result.statistic, 2))

print("P-value:",
      round(mannwhitney_result.pvalue, 6))

# ----------------------------------------
# 5. DECISION CHANGES VS POSTPONEMENT
# ----------------------------------------

print("\n5. DECISION CHANGES VS POSTPONEMENT")
print("-" * 60)

contingency_table = pd.crosstab(
    decisions["Changed_Decision"],
    decisions["Postponed"]
)

print("\nContingency Table:")
print(contingency_table)

chi_result = stats.chi2_contingency(
    contingency_table
)

print("\nChi-square statistic:",
      round(chi_result.statistic, 4))

print("P-value:",
      round(chi_result.pvalue, 6))

print("Degrees of freedom:",
      chi_result.dof)

# ----------------------------------------
# 6. SATISFACTION BY CATEGORY
# ----------------------------------------

print("\n6. SATISFACTION BY DECISION CATEGORY")
print("-" * 60)

satisfaction_data = decisions.dropna(
    subset=["Decision_Category", "Satisfaction_Rating"]
)

category_groups = [
    group["Satisfaction_Rating"].values
    for category, group in satisfaction_data.groupby(
        "Decision_Category"
    )
]

kruskal_result = stats.kruskal(*category_groups)

print("Kruskal-Wallis statistic:",
      round(kruskal_result.statistic, 4))

print("P-value:",
      round(kruskal_result.pvalue, 6))

satisfaction_summary = satisfaction_data.groupby(
    "Decision_Category"
).agg(
    Total_Decisions=("Decision_ID", "count"),
    Average_Satisfaction=("Satisfaction_Rating", "mean"),
    Median_Satisfaction=("Satisfaction_Rating", "median")
).round(2)

print("\nCategory Satisfaction Summary:")
print(satisfaction_summary)

# ----------------------------------------
# 7. SAVE RESULTS
# ----------------------------------------

results = pd.DataFrame({
    "Analysis": [
        "Options vs Duration - Spearman",
        "Postponed vs Duration - Mann Whitney",
        "Changed Decision vs Postponement - Chi Square",
        "Satisfaction by Category - Kruskal Wallis"
    ],
    "Statistic": [
        spearman_result.statistic,
        mannwhitney_result.statistic,
        chi_result.statistic,
        kruskal_result.statistic
    ],
    "P_Value": [
        spearman_result.pvalue,
        mannwhitney_result.pvalue,
        chi_result.pvalue,
        kruskal_result.pvalue
    ]
})

results = results.round(6)

results.to_csv(
    OUTPUT_PATH / "statistical_test_results.csv",
    index=False
)

satisfaction_summary.to_csv(
    OUTPUT_PATH / "satisfaction_by_category.csv"
)

contingency_table.to_csv(
    OUTPUT_PATH / "decision_change_postponement_table.csv"
)

print("\nResults saved successfully.")

# ----------------------------------------
# 8. VISUALIZATION
# ----------------------------------------

sns.set_theme(style="whitegrid")

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=decisions,
    x="Postponed",
    y="Duration_Minutes"
)

plt.title("Decision Duration by Postponement Status")
plt.xlabel("Postponed")
plt.ylabel("Duration (Minutes)")

plt.tight_layout()

plt.savefig(
    CHART_PATH / "01_duration_by_postponement.png",
    dpi=300
)

plt.close()

# ----------------------------------------
# 9. FINAL MESSAGE
# ----------------------------------------

print("\n" + "=" * 60)
print("STATISTICAL ANALYSIS COMPLETED")
print("=" * 60)

print("\nResults folder:")
print(OUTPUT_PATH)

print("\nCharts folder:")
print(CHART_PATH)