### Day 79 - Handling Missing Values in Pandas

# Overview

Learned how to identify, count, remove, and replace missing values in Pandas DataFrames. Missing-value handling is an important part of data preprocessing and analysis.

# Topics Covered

1. Understanding Missing Values

- What are missing values?
- "NaN" and "None"
- Why missing values occur in datasets

2. Detecting Missing Values

- "isna()"
- "notna()"
- "isnull()"

3. Counting Missing Values

- "df.isna().sum()"
- "df.isna().sum().sum()"
- "idxmax()" to identify the column with the most missing values

4. Removing Missing Values

- "dropna()"
- "axis=0" and "axis=1"
- "how="any"" and "how="all""
- "subset" parameter

5. Filling Missing Values

- "fillna()"
- Replacing missing values with specific values
- Updating DataFrame columns

6. Statistical Imputation

- Mean imputation
- Median imputation
- Mode imputation

# Practical Work

Practiced missing-value handling using a student dataset containing Name, Age, Marks, and Department columns.

# Tasks included:

- Detecting missing values
- Counting missing values in each column
- Removing rows and columns with missing values
- Filling missing values with specific values
- Applying mean, median, and mode imputation
- Understanding when to use each imputation method

# Key Learnings

- "isna()" identifies missing values.
- "notna()" identifies available values.
- "dropna()" removes missing data.
- "fillna()" replaces missing data.
- Mean is useful for reasonably balanced numerical data.
- Median is useful when outliers are present.
- Mode is useful for categorical data.

Status

Day 79 Completed