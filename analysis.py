import pandas as pd

# Load dataset
df = pd.read_csv("data/expenses.csv")

# Display dataset
print("========== EXPENSE DATA ==========")
print(df)

# Display first five records
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head())

# Display dataset information
print("\n========== DATASET INFORMATION ==========")
print(df.info())

# =====================================
# STEP 2: BASIC DATA EXPLORATION
# =====================================

# Dataset shape
print("\n========== DATASET SHAPE ==========")
print("Rows and Columns:", df.shape)

# Column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicates:", df.duplicated().sum())

# Unique expense categories
print("\n========== EXPENSE CATEGORIES ==========")
print(df["Category"].unique())

# =====================================
# STEP 3: CATEGORY-WISE EXPENSE ANALYSIS
# =====================================

# Total expense by category
print("\n========== TOTAL EXPENSE BY CATEGORY ==========")

category_expense = df.groupby("Category")["Amount"].sum()

print(category_expense)

# Sort categories by total expense
print("\n========== EXPENSE RANKING ==========")

print(category_expense.sort_values(ascending=False))

# =====================================
# STEP 4: MONTHLY EXPENSE ANALYSIS
# =====================================

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Extract month from Date
df["Month"] = df["Date"].dt.month_name()

# Calculate total expenses month-wise
print("\n========== MONTHLY EXPENSE ANALYSIS ==========")

monthly_expense = df.groupby("Month")["Amount"].sum()

print(monthly_expense)

# =====================================
# STEP 5: OVERALL EXPENSE SUMMARY
# =====================================

print("\n========== OVERALL EXPENSE SUMMARY ==========")

total_expense = df["Amount"].sum()
average_expense = df["Amount"].mean()
highest_expense = df["Amount"].max()
lowest_expense = df["Amount"].min()

print("Total Expense: ₹", total_expense)
print("Average Expense: ₹", round(average_expense, 2))
print("Highest Expense: ₹", highest_expense)
print("Lowest Expense: ₹", lowest_expense)

# =====================================
# STEP 6: DATA VISUALIZATION
# =====================================

import matplotlib.pyplot as plt

# Category-wise expense bar chart
category_expense = df.groupby("Category")["Amount"].sum()

plt.figure(figsize=(10, 5))

plt.bar(category_expense.index, category_expense.values)

plt.title("Total Expenses by Category")
plt.xlabel("Expense Category")
plt.ylabel("Total Amount (₹)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# =====================================
# STEP 7: MONTHLY EXPENSE VISUALIZATION
# =====================================

# Calculate monthly expenses
monthly_expense = df.groupby(
    df["Date"].dt.month
)["Amount"].sum()

# Get month names
month_names = [
    "January", "February", "March", "April", "May"
]

plt.figure(figsize=(10, 5))

plt.plot(
    month_names,
    monthly_expense.values,
    marker="o",
    linestyle="-"
)

plt.title("Monthly Expense Trend")
plt.xlabel("Month")
plt.ylabel("Total Expense (₹)")

plt.grid(True)
plt.tight_layout()
plt.show()

# =====================================
# STEP 8: EXPENSE DISTRIBUTION
# =====================================

# Calculate category-wise expenses
category_expense = df.groupby("Category")["Amount"].sum()

plt.figure(figsize=(8, 8))

plt.pie(
    category_expense.values,
    labels=category_expense.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Expense Distribution by Category")

plt.tight_layout()
plt.show()