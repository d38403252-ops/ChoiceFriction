# ChoiceFriction — Exploratory Data Analysis Findings

## 1. Project Overview

ChoiceFriction is a data analytics project designed to explore decision-making patterns, decision duration, available options, postponement, changes in decisions, and satisfaction ratings.

**Dataset:** Synthetic dataset created for educational and analytical purposes.

**Participants:** 300 simulated participants.

**Decision Records:** 4,482 records.

## 2. Dataset Overview

| Dataset | Records |
|---|---:|
| Participants | 300 |
| Decisions | 4,482 |
| Decision Options | 20,844 |

The dataset contains demographic categories, decision information, decision duration, number of available options, postponement status, changes in decisions, completion status, and satisfaction ratings.

## 3. Decision Duration Analysis

- Average decision duration: 23.38 minutes
- Median decision duration: 15 minutes
- Minimum recorded duration: 1 minute
- Maximum recorded duration: 240 minutes

The average duration is higher than the median, suggesting that some longer-duration decisions influence the average.

## 4. Decision Postponement Analysis

Approximately 23.85% of the simulated decision records were marked as postponed.

This metric can help explore the relationship between decision postponement and decision characteristics.

## 5. Decision Completion Analysis

Approximately 94.29% of simulated decision records were marked as completed.

Records without a final choice may represent incomplete or postponed decisions and should not automatically be removed.

## 6. Data Quality Findings

- Participants dataset: 300 records
- Duplicate participant records: None detected
- Decision records: 4,482
- Duplicate decision records: None detected
- Decision option records: 20,844
- Duplicate option records: None detected

Missing values were detected in the Final_Choice column. These values were retained for analysis because some decisions may not have been completed.

## 7. Visualizations

The project generated eight charts:

1. Decision Categories
2. Decision Duration Distribution
3. Number of Available Options
4. Postponed Decisions
5. Changed Decisions
6. Satisfaction Ratings
7. Number of Options vs Decision Duration
8. Decision Duration by Category

## 8. Conclusion

The exploratory analysis establishes the structure and characteristics of the synthetic dataset.

The next stages of the project will investigate statistical relationships, perform SQL-based analysis, develop an interactive application, and build a Power BI dashboard.

**Disclaimer:** All participant and decision data used in this project are synthetic. Findings are simulated and should not be interpreted as conclusions about real-world human behaviour.
