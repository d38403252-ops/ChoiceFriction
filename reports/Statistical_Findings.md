# ChoiceFriction — Statistical Analysis Findings

## 1. Objective

The purpose of this analysis is to investigate statistical relationships between decision characteristics using the ChoiceFriction synthetic dataset.

The analyses include correlation, group comparison, association testing, and satisfaction comparison.

## 2. Options vs Decision Duration

**Test:** Spearman Rank Correlation

- Correlation coefficient: 0.194262
- P-value: 0.000000 (rounded)

### Interpretation

A weak positive association was observed between the number of available options and decision duration. Decisions with more options tended to have somewhat longer durations in the simulated dataset.

This association does not establish causation.

## 3. Postponement vs Decision Duration

**Test:** Mann–Whitney U Test

- U statistic: 2,324,795.5
- P-value: 0.000000 (rounded)

### Interpretation

A statistically significant difference in decision-duration distributions was detected between postponed and non-postponed decisions.

The direction and size of the difference should be assessed using group averages, medians, and additional effect-size analysis.

## 4. Decision Changes vs Postponement

**Test:** Chi-Square Test of Independence

- Chi-square statistic: 1.195616
- P-value: 0.274200

### Interpretation

No statistically significant association was detected between decision changes and postponement status.

## 5. Satisfaction by Decision Category

**Test:** Kruskal–Wallis Test

- Statistic: 5.968067
- P-value: 0.543483

### Interpretation

No statistically significant difference in satisfaction distributions was detected across decision categories.

## 6. Summary

| Analysis | Result |
|---|---|
| Options vs Duration | Weak positive association |
| Postponement vs Duration | Significant difference detected |
| Decision Changes vs Postponement | No significant association detected |
| Satisfaction by Category | No significant difference detected |

## 7. Limitations

- The dataset is synthetic and simulated.
- Statistical results do not represent actual human behaviour.
- Statistical significance does not establish causation.
- Further analysis is needed to evaluate effect sizes and practical importance.
- Results should be interpreted within the context of the synthetic data generation process.

## 8. Tools Used

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn

**Project:** ChoiceFriction — Decision-Making Behaviour Analytics
