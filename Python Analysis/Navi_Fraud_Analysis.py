import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import os

# 1. Load dataset
file_path = "Dataset/PS_20174392719_1491204439457_log.csv"

df = pd.read_csv(file_path)


# Create Output Folder
output_folder = "Navi_Python_Results"
os.makedirs(output_folder, exist_ok=True)

print("Dataset Loaded Successfully")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. DATA INSPECTION
print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 3. TRANSACTION DISTRIBUTION
transaction_counts = df["type"].value_counts()

print("\nTransaction Type Distribution:")
print(transaction_counts)

transaction_counts.to_csv(
    os.path.join(output_folder, "Transaction_Type_Distribution.csv")
)

# 4. FRAUD VS NON-FRAUD ANALYSIS
fraud_counts = df["isFraud"].value_counts()

fraud_percentage = df["isFraud"].value_counts(normalize=True) * 100

print("\nFraud vs Non-Fraud Counts:")
print(fraud_counts)

print("\nFraud Percentage:")
print(fraud_percentage)

fraud_summary = pd.DataFrame({
    "isFraud": [0, 1],
    "Count": [
        fraud_counts.get(0, 0),
        fraud_counts.get(1, 0)
    ],
    "Percentage": [
        fraud_percentage.get(0, 0),
        fraud_percentage.get(1, 0)
    ]
})

fraud_summary.to_csv(
    os.path.join(output_folder, "Fraud_Summary.csv"),
    index=False
)

# 5. FRAUD ANALYSIS BY TRANSACTION TYPE
fraud_by_type = df[df["isFraud"] == 1]["type"].value_counts()

fraud_rate_by_type = df.groupby("type")["isFraud"].mean() * 100

fraud_type_analysis = df.groupby("type").agg(
    Total_Transactions=("isFraud", "count"),
    Fraud_Transactions=("isFraud", "sum"),
    Total_Transaction_Amount=("amount", "sum")
)

fraud_type_analysis["Fraud_Rate_Percentage"] = (
    fraud_type_analysis["Fraud_Transactions"]
    / fraud_type_analysis["Total_Transactions"]
) * 100

print("\nFraud Transactions by Type:")
print(fraud_by_type)

print("\nFraud Rate by Type:")
print(fraud_rate_by_type.sort_values(ascending=False))

print("\nDetailed Type Analysis:")
print(fraud_type_analysis)

fraud_type_analysis.to_csv(
    os.path.join(output_folder, "Fraud_By_Transaction_Type.csv")
)

# 6. FRAUD AMOUNT ANALYSIS
fraud_data = df[df["isFraud"] == 1]
genuine_data = df[df["isFraud"] == 0]

fraud_amount_summary = fraud_data["amount"].describe()

print("\nFraud Transaction Amount Summary:")
print(fraud_amount_summary)

print("\nTotal Fraud Amount:")
print(fraud_data["amount"].sum())

print("\nAverage Fraud Amount:")
print(fraud_data["amount"].mean())

amount_analysis = pd.DataFrame({
    "Category": ["Fraud", "Genuine"],
    "Transaction_Count": [
        len(fraud_data),
        len(genuine_data)
    ],
    "Total_Amount": [
        fraud_data["amount"].sum(),
        genuine_data["amount"].sum()
    ],
    "Average_Amount": [
        fraud_data["amount"].mean(),
        genuine_data["amount"].mean()
    ]
})

amount_analysis.to_csv(
    os.path.join(output_folder, "Fraud_Amount_Analysis.csv"),
    index=False
)

# 7. FRAUD TRANSACTIONS BY TIME STEP
fraud_by_step = fraud_data.groupby("step").size()

fraud_by_step.to_csv(
    os.path.join(output_folder, "Fraud_By_Step.csv")
)

fraud_step_analysis = df.groupby("step").agg(
    Total_Transactions=("isFraud", "count"),
    Fraud_Transactions=("isFraud", "sum")
)

fraud_step_analysis["Fraud_Rate_Percentage"] = (
    fraud_step_analysis["Fraud_Transactions"]
    / fraud_step_analysis["Total_Transactions"]
) * 100

fraud_step_analysis.to_csv(
    os.path.join(output_folder, "Step_Analysis.csv")
)

# 8. FRAUD BALANCE ANALYSIS
fraud_balance_analysis = fraud_data[[
    "amount",
    "oldbalanceOrg",
    "newbalanceOrig",
    "oldbalanceDest",
    "newbalanceDest"
]].describe()

print("\nFraud Balance Analysis:")
print(fraud_balance_analysis)

fraud_balance_analysis.to_csv(
    os.path.join(output_folder, "Fraud_Balance_Statistics.csv")
)

# 9. FLAGGED FRAUD ANALYSIS
flagged_analysis = df.groupby("isFlaggedFraud").agg(
    Total_Transactions=("isFraud", "count"),
    Actual_Fraud=("isFraud", "sum"),
    Total_Amount=("amount", "sum")
)

print("\nFlagged Fraud Analysis:")
print(flagged_analysis)

flagged_analysis.to_csv(
    os.path.join(output_folder, "Flagged_Fraud_Analysis.csv")
)

# 10. FRAUD TRANSACTION TYPE CHART
fraud_by_type.plot(
    kind="bar",
    figsize=(8, 5),
    title="Fraud Transactions by Transaction Type"
)

plt.xlabel("Transaction Type")
plt.ylabel("Fraud Transaction Count")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Fraud_By_Type.png")
)

plt.close()

# 11. FRAUD RATE BY TYPE CHART
fraud_rate_by_type.sort_values(ascending=False).plot(
    kind="bar",
    figsize=(8, 5),
    title="Fraud Rate by Transaction Type"
)

plt.xlabel("Transaction Type")
plt.ylabel("Fraud Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Fraud_Rate_By_Type.png")
)

plt.close()

# 12. FRAUD VS GENUINE TRANSACTION CHART
fraud_counts.plot(
    kind="bar",
    figsize=(7, 5),
    title="Fraud vs Genuine Transactions"
)

plt.xlabel("Transaction Status (0=Genuine, 1=Fraud)")
plt.ylabel("Transaction Count")
plt.ticklabel_format(axis="y", style="plain")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Fraud_vs_Genuine.png")
)

plt.close()

# 13. FRAUD AMOUNT DISTRIBUTION
plt.figure(figsize=(8, 5))

plt.hist(
    fraud_data["amount"],
    bins=50
)

plt.title("Fraud Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency")

plt.gca().xaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f'{x/100000:.1f} L')
)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Fraud_Amount_Distribution.png")
)

plt.close()

# 14. FRAUD VS GENUINE TOTAL AMOUNT CHART
total_amounts = amount_analysis.set_index("Category")["Total_Amount"]

total_amounts.plot(
    kind="bar",
    figsize=(8, 5),
    title="Total Transaction Amount: Fraud vs Genuine"
)

plt.xlabel("Transaction Category")
plt.ylabel("Total Transaction Amount")

plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f'{x/10000000:.1f} Cr')
)

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Total_Amount_Fraud_vs_Genuine.png")
)

plt.close()

# 15. FRAUD TRANSACTIONS OVER TIME
fraud_by_step.plot(
    kind="line",
    figsize=(10, 5),
    title="Fraud Transactions Across Time Steps"
)

plt.xlabel("Step")
plt.ylabel("Fraud Transaction Count")
plt.ticklabel_format(axis="y", style="plain")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Fraud_Over_Time.png")
)

plt.close()

# 16. SAVE FINAL RESULTS
print("\nAnalysis Completed Successfully!")
print("Results Saved In:", output_folder)
