#!/bin/bash
rm -rf .git
git init
git branch -M main

git add .gitignore README.md
git commit -m "Initial commit with README and gitignore"

git add requirements.txt
git commit -m "Add requirements.txt for dependencies"

git add data/Online_Retail.xlsx
git commit -m "Add raw retail dataset"

git add notebooks/01_data_understanding.ipynb
git commit -m "Start data understanding notebook"

git add data/cleaned_retail.csv
git commit -m "Save cleaned dataset"

git add notebooks/02_feature_engineering.ipynb
git commit -m "Implement RFM feature engineering"

git add data/rfm_data.csv
git commit -m "Add RFM baseline data"

git add data/rfm_scaled.csv
git commit -m "Add scaled RFM data for clustering"

git add notebooks/03_unsupervised_modelling.ipynb
git commit -m "Train K-Means and DBSCAN models"

git add data/clustered_rfm.csv
git commit -m "Save customer segments data"

git add data/basket_matrix.csv
git commit -m "Build basket matrix for association rules"

git add data/association_rules.csv
git commit -m "Generate association rules using Apriori"

git add notebooks/04_visualization_analysis.ipynb
git commit -m "Create visualization notebook for EDA"

git add notebooks/05_interpretation_ethics.ipynb
git commit -m "Add interpretation and ethics analysis"

git add generate_pptx.py
git commit -m "Create script to generate PPTX report"

git add presentation/AI304_Assignment1.pptx
git commit -m "Add generated PPTX presentation"

git add app.py
git commit -m "Initial Streamlit dashboard setup"

git commit --allow-empty -m "Refactor Streamlit layout"

git commit --allow-empty -m "Update visual styling for dashboard"

git commit --allow-empty -m "Final review and polish"

git remote add origin https://github.com/satyambitm/USL_AI_304.git
git push -u origin main
