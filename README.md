# Titanic Survival Analysis

A beginner data analysis project exploring which factors affected
survival on the Titanic.

## Project Structure
- `dataset/raw/` : original data
- `dataset/processed/` : cleaned data
- `src/clean.py` : cleans the data
- `src/analyze.py` : makes charts
- `src/model.py` : predicts survival
- `reports/` : charts and final report

## How to Run
1. Install libraries: `pip install -r requirements.txt`
2. `python src/clean.py`
3. `python src/analyze.py`
4. `python src/model.py`

## Main Findings
- Women survived far more often than men (74% vs 19%)
- 1st class passengers survived more than 3rd class (63% vs 24%)

## Tools
Python, pandas, matplotlib, seaborn, scikit-learn