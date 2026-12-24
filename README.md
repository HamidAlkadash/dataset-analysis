# Restaurant Tips Dataset Analysis

## Project overview
This project analyzes restaurant bills and tips using Python, Pandas, and NumPy. It demonstrates data inspection, missing-value handling, filtering, calculated columns, sorting, grouping, NumPy statistics, and normalization.

## Dataset
- **Dataset:** Seaborn Tips (restaurant bills and tips)
- **Size:** 244 rows and 7 columns
- **Source:** [Seaborn sample datasets – tips.csv](https://github.com/mwaskom/seaborn-data/blob/master/tips.csv)
- The CSV includes a small number of intentionally missing values in selected columns so the cleaning steps can be demonstrated.

## Project structure
```text
dataset-analysis/
├── data/tips.csv
├── results/summary.csv
├── analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Results
The script groups the cleaned records by dining time and calculates the average and maximum total bill, plus the number of records in each group. It saves this grouped table to `results/summary.csv`. It also calculates a Z-score for every total bill using NumPy and stores the values in the `total_bill_z_score` column. Z-scores show how far each bill is from the dataset mean in standard-deviation units.

## How to run
1. Install Python 3.9 or newer.
2. (Optional) Create and activate a virtual environment.
3. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the analysis:
   ```bash
   python analysis.py
   ```

## Limitations
This dataset is a small sample from a limited restaurant context, so its patterns may not represent all restaurants or customers. The analysis describes associations in the sample and does not establish cause and effect.

## Git workflow
The project uses separate branches and commits to record changes. Use `git log --oneline --graph --all` to inspect the repository history.
