# Restaurant Tips Dataset Analysis

## Project overview
This project analyzes a real restaurant bills-and-tips dataset using **Pandas** and **NumPy**. It demonstrates data inspection, missing-value handling, row/column selection, filtering, a calculated column, sorting, grouping, NumPy statistics, threshold selection, and normalization.

## Dataset
- **Dataset:** Tips (restaurant bills and tips)
- **Rows and columns:** 244 rows and 7 columns
- **Source:** [Seaborn sample datasets – tips.csv](https://github.com/mwaskom/seaborn-data/blob/master/tips.csv)
- **Raw CSV:** https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv

The original dataset is a real sample dataset. To demonstrate the assignment's missing-value cleaning requirement, a few values were deliberately set to missing in `total_bill`, `tip`, and `smoker`. This is documented and reproducible in the dataset preparation; no other records were invented.

## Project structure
```text
dataset-analysis/
├── data/
│   ├── tips.csv
│   └── tips_cleaned.csv       # created when analysis.py runs
├── analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to run
1. Install Python 3.9 or newer.
2. (Recommended) Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the analysis from the project folder:
   ```bash
   python analysis.py
   ```

## Findings
The dataset contains 244 restaurant transactions and includes bill amount, tip, customer group size, day, and dining time. The average bill is about $20.87 for Dinner (176 records) and $17.17 for Lunch (68 records). The largest bill is $50.81, and 97 transactions have bills above the overall mean of about $19.84. The analysis also calculates tip percentage for each transaction and sorts the five highest percentages. The results describe patterns in this sample only; they do not prove that dining time or group size causes a higher bill or tip. One limitation is that the dataset represents a limited restaurant sample and may not reflect restaurants or customers in other locations. A few missing values were deliberately introduced to practice the required cleaning methods.

## Git workflow
The repository history contains multiple small commits. The NumPy work was completed on the `numpy-analysis` branch and merged into `main`. Use `git log --oneline --graph --all` to inspect the history.

## Reproducibility
The CSV included in `data/` is ready to use; running the script recreates `data/tips_cleaned.csv`.
