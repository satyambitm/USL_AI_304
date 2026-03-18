# AI304 Assignment 1 — Consumer Purchase Behaviour Pattern Discovery

**Course:** AI304 – Artificial Intelligence  
**Semester:** Spring 2026  
**Student Name:** [Your Name]  
**Roll Number:** [Your Roll Number]

---

## Problem Statement

This project applies unsupervised learning techniques to discover consumer purchase behaviour patterns from the UCI Online Retail dataset. Using **RFM (Recency, Frequency, Monetary)** feature engineering, **K-Means clustering**, and **Apriori association rule mining**, we segment customers into actionable groups and uncover product co-purchase patterns—enabling data-driven decisions for marketing, inventory management, and customer retention strategies.

---

## Dataset

- **Source:** [UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/ml/datasets/Online+Retail)
- **Direct Download:** [Online_Retail.xlsx](https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx)
- **Details:** 541,909 transactions × 8 columns, covering Dec 2010 – Dec 2011, from a UK-based online retailer across 38 countries.

### Download Instructions

1. Download `Online_Retail.xlsx` from the link above.
2. Place it in the `data/` directory:
   ```
   ai304-assignment1/data/Online_Retail.xlsx
   ```

---

## Execution Order

Run notebooks **sequentially** in this order:

| Step | Notebook | Purpose | Key Outputs |
|------|----------|---------|-------------|
| 1 | `01_data_understanding.ipynb` | Load, audit, clean raw data | `data/cleaned_retail.csv` |
| 2 | `02_feature_engineering.ipynb` | Build RFM features & basket matrix | `data/rfm_data.csv`, `data/basket_matrix.csv` |
| 3 | `03_unsupervised_modelling.ipynb` | Apriori rules + K-Means clustering | `data/association_rules.csv`, `data/clustered_rfm.csv` |
| 4 | `04_visualization_analysis.ipynb` | All visualizations for reporting | Inline plots |
| 5 | `05_interpretation_ethics.ipynb` | Business insights & ethics discussion | Validation metrics |

---

## Requirements

- **Python:** 3.10+
- **Install dependencies:**
  ```bash
  pip install -r requirements.txt
  ```

### Library Versions

| Library | Minimum Version | Purpose |
|---------|----------------|---------|
| pandas | 2.x | Data manipulation |
| numpy | 1.24 | Numerical operations |
| matplotlib | 3.8 | Static plotting |
| seaborn | 0.13 | Statistical visualization |
| scikit-learn | 1.4 | Clustering & preprocessing |
| mlxtend | 0.23 | Apriori & association rules |
| openpyxl | 3.1 | Excel file reading |
| plotly | 5.18 | Interactive 3D plots |
| scipy | 1.11 | Scientific computing |
| kneed | 0.8 | Optimal k detection |
| yellowbrick | 1.5 | ML visualization |

---

## Repository Structure

```
ai304-assignment1/
│
├── README.md
├── requirements.txt
│
├── data/
│   └── Online_Retail.xlsx          ← download from UCI link
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_unsupervised_modelling.ipynb
│   ├── 04_visualization_analysis.ipynb
│   └── 05_interpretation_ethics.ipynb
│
└── presentation/
    └── AI304_Assignment1.pptx
```

---

## How to Interpret Outputs

1. **Notebook 01:** Produces a cleaned dataset (`cleaned_retail.csv`) with ~400k valid UK transactions. Inspect EDA plots for data distributions and quality.
2. **Notebook 02:** Creates customer-level RFM features and a binary basket matrix for association rule mining. Check the correlation heatmap for feature relationships.
3. **Notebook 03:** Contains the trained association rules (sorted by lift) and K-Means cluster assignments. Look at the elbow curve and silhouette scores to understand why a particular k was chosen.
4. **Notebook 04:** All visualizations for the presentation and report. Each plot has a title and axis labels for self-contained interpretation.
5. **Notebook 05:** Business-readable cluster descriptions, product recommendation mappings, and ethical considerations discussion with validation metrics.

---

## License

This project is for educational purposes as part of the AI304 course assignment.
