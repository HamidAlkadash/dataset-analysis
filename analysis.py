"""Analyze the restaurant tips dataset using Pandas and NumPy."""

from pathlib import Path
import numpy as np
import pandas as pd

PROJECT_DIR = Path(__file__).parent
DATA_FILE = PROJECT_DIR / "data" / "tips.csv"
RESULTS_DIR = PROJECT_DIR / "results"


def main():
    # Load and inspect the dataset.
    df = pd.read_csv(DATA_FILE)
    print("FIRST FIVE ROWS")
    print(df.head())
    print("\\nSHAPE:", df.shape)
    print("\\nDATA TYPES")
    print(df.dtypes)
    print("\\nMISSING VALUES BEFORE CLEANING")
    print(df.isna().sum())

    # Fill numeric missing values with the median because it is less affected
    # by unusually large bills or tips. Fill the categorical smoker column
    # with its mode because it contains text labels.
    df["total_bill"] = df["total_bill"].fillna(df["total_bill"].median())
    df["tip"] = df["tip"].fillna(df["tip"].median())
    df["smoker"] = df["smoker"].fillna(df["smoker"].mode()[0])
    print("\\nMISSING VALUES AFTER CLEANING")
    print(df.isna().sum())

    # Select rows and columns with label-based loc and position-based iloc.
    print("\\nLOC EXAMPLE")
    print(df.loc[0:4, ["total_bill", "tip", "day"]])
    print("\\nILOC EXAMPLE")
    print(df.iloc[0:5, 0:3])

    # Filter with conditions on two columns.
    filtered = df[(df["total_bill"] > 20) & (df["size"] >= 3)]
    print("\\nBILLS OVER $20 WITH AT LEAST 3 PEOPLE")
    print(filtered.head())

    # Create a calculated column and sort to show the five highest values.
    df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100
    print("\\nTOP 5 TIP PERCENTAGES")
    print(df.sort_values("tip_percentage", ascending=False).head(5))

    # Assignment 3: grouped summary with mean and maximum, saved as CSV.
    summary = df.groupby("time").agg(
        average_total_bill=("total_bill", "mean"),
        maximum_total_bill=("total_bill", "max"),
        record_count=("total_bill", "count"),
    ).reset_index()
    RESULTS_DIR.mkdir(exist_ok=True)
    summary.to_csv(RESULTS_DIR / "summary.csv", index=False)
    print("\\nGROUPED SUMMARY")
    print(summary)

    # NumPy calculations on total_bill.
    bills = df["total_bill"].to_numpy()
    mean_bill = np.mean(bills)
    std_bill = np.std(bills)
    print("\\nNUMPY MEAN:", mean_bill)
    print("NUMPY STANDARD DEVIATION:", std_bill)
    print("MAXIMUM BILL:", np.max(bills))
    print("MAXIMUM POSITION:", np.argmax(bills))
    print("BILLS ABOVE MEAN:", np.where(bills > mean_bill)[0])

    # Normalize with broadcasting and add the z-score as a new DataFrame column.
    df["total_bill_z_score"] = (bills - bills.mean()) / bills.std()
    print("\\nFIRST 5 Z-SCORES")
    print(df["total_bill_z_score"].head())

    # Pandas std() uses ddof=1 (sample); NumPy std() defaults to ddof=0 (population).
    print("\\nPANDAS SAMPLE STD:", df["total_bill"].std())
    print("NUMPY POPULATION STD:", np.std(bills))

    df.to_csv(PROJECT_DIR / "data" / "tips_cleaned.csv", index=False)
    print("\\nSaved results/summary.csv and data/tips_cleaned.csv")


if __name__ == "__main__":
    main()
