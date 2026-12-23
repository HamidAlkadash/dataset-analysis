"""Analyze the restaurant tips dataset using Pandas and NumPy."""

from pathlib import Path
import numpy as np
import pandas as pd

DATA_FILE = Path(__file__).parent / "data" / "tips.csv"


def main():
    # 1. Load the CSV and inspect its structure.
    df = pd.read_csv(DATA_FILE)
    print("FIRST FIVE ROWS")
    print(df.head())
    print("\nSHAPE:", df.shape)
    print("\nDATA TYPES")
    print(df.dtypes)
    print("\nMISSING VALUES BEFORE CLEANING")
    print(df.isna().sum())

    # 2. Clean missing values. Median is suitable for numeric columns because
    # it is less affected by unusually large bills/tips. Mode is used for the
    # categorical smoker column because it contains labels, not numbers.
    df["total_bill"] = df["total_bill"].fillna(df["total_bill"].median())
    df["tip"] = df["tip"].fillna(df["tip"].median())
    df["smoker"] = df["smoker"].fillna(df["smoker"].mode()[0])
    print("\nMISSING VALUES AFTER CLEANING")
    print(df.isna().sum())

    # 3. Select data with loc (labels) and iloc (integer positions).
    print("\nLOC EXAMPLE")
    print(df.loc[0:4, ["total_bill", "tip", "day"]])
    print("\nILOC EXAMPLE")
    print(df.iloc[0:5, 0:3])

    # 4. Filter using conditions on two columns.
    selected = df[(df["total_bill"] > 20) & (df["size"] >= 3)]
    print("\nBILLS OVER $20 WITH AT LEAST 3 PEOPLE")
    print(selected.head())
    print("Matching rows:", len(selected))

    # 5. Create a new column from existing columns.
    df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100

    # 6. Sort values and show the five highest tip percentages.
    print("\nTOP 5 TIP PERCENTAGES")
    print(df.sort_values("tip_percentage", ascending=False).head(5))

    # 7. Group by dining time and calculate two statistics.
    print("\nAVERAGE BILL AND NUMBER OF RECORDS BY TIME")
    print(df.groupby("time").agg(
        average_bill=("total_bill", "mean"),
        record_count=("total_bill", "count")
    ))

    # 8. NumPy work: convert the cleaned total_bill column to an array.
    bills = df["total_bill"].to_numpy()
    mean_bill = np.mean(bills)
    std_bill = np.std(bills)  # NumPy default ddof=0 (population standard deviation)
    max_bill = np.max(bills)
    max_position = np.argmax(bills)

    print("\nNUMPY RESULTS FOR TOTAL BILL")
    print("Mean:", round(mean_bill, 3))
    print("Standard deviation:", round(std_bill, 3))
    print("Maximum:", round(max_bill, 3))
    print("Maximum position (argmax):", int(max_position))

    # Label bills above the overall mean using np.where.
    bill_labels = np.where(bills > mean_bill, "Above average", "At/below average")
    print("Above-average bills:", int(np.sum(bill_labels == "Above average")))

    # Normalize with broadcasting: subtract the mean and divide by std.
    normalized_bills = (bills - bills.mean()) / bills.std()
    df["total_bill_normalized"] = normalized_bills
    print("First 5 normalized values:", np.round(normalized_bills[:5], 3))

    # Pandas Series.std() uses ddof=1 by default (sample standard deviation),
    # while np.std() uses ddof=0 by default (population standard deviation).
    print("\nPANDAS SAMPLE STD:", round(df["total_bill"].std(), 3))
    print("NUMPY POPULATION STD:", round(np.std(bills), 3))
    output_file = Path(__file__).parent / "data" / "tips_cleaned.csv"
    df.to_csv(output_file, index=False)
    print("\nSaved cleaned data to:", output_file.relative_to(Path(__file__).parent))


if __name__ == "__main__":
    main()
