# Module 14
# Camdyn Schatz
# SELF ASSESMENT QUESTIONS:
# 1. Choosing to drop or fill missing values is the most ambiguous to me because filling can change the real sale
# trends, while dropping can throw away renvenue that is needed. I would want to know why thr certain data is missing.
# 2. Yes, I think they would understand because only the important steps are left in my code, making it short and clear
# to understand.
# 3. The most unecpected discovery I made was seeing the negative minimum values in quantity-sold and renvenue alongside 
# the max value of 9999. 
# --- Exercise 1 ---
from datetime import date

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())

# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(list(df.columns))

# --- Exercise 3 ---
print("Shape before:", df.shape)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
df = df.dropna(subset=["order_id", "order_date"])
print("Shape after:", df.shape)
print(df.isnull().sum())

# --- Exercise 4 ---
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("NaT count in order_date:", df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# --- Exercise 5 ---
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after dropping duplicates:", df.shape)

# --- Exercise 6 ---
print(df.describe())

df = df[df["quantity_sold"] != 9999]
print("Shape after removing 9999 placeholder:", df.shape)

# --- Exercise 7 ---
df.to_csv("data/clean_sales.csv", index=False)

df_check1 = pd.read_csv("data/clean_sales.csv")
print(df_check1.info())

df_check2 = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df_check2.info())