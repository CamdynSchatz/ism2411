# Camdyn Schatz
# Lab 13
# SELF ASSESMENT QUESTIONS:
# 1. A boolean filter is a way to filter different data by checking if it is true or 
# false, the it returns that data into a new row if it was true.
# 2. The difference between df["revenue"] and df[["revenue"]] is that the first one 
# returns a Series object while the second one returns a DataFrame object. 
# Knowing this distinction is important because it affects how you can manipulate 
# and analyze the data.
# 3. If a colleague asked me to explain why I would choose pandas for this task, I
# would explain that pandas is very easy to use and has a lot of different functions
# built in that helps to make it easy to see and understand data.

# --- Exercise 1 ---
import pandas as pd
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# --- Exercise 3 ---
print(df.sort_values('revenue', ascending=False).head(5))
# --- Exercise 4 ---
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# --- Exercise 6 ---
print(df['region'].unique())
print(df['region'].value_counts())

# --- Exercise 7 ---
subset_df = df[['region', 'product', 'revenue']]
print(subset_df.shape)

# --- Exercise 8 ---
df.to_csv('data/explored.csv', index=False)