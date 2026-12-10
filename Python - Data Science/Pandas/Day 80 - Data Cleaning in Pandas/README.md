### Day 80 - Data Cleaning in Pandas

# Overview

Learned how to clean messy datasets using Pandas. Practiced removing duplicate records, standardizing text, cleaning column names, replacing inconsistent values, and converting data types.

# Topics Covered

1. Duplicate Records

- "duplicated()"
- "drop_duplicates()"
- "keep="first""
- "keep="last""
- "keep=False"
- "subset" parameter

2. Cleaning Column Names

- "df.columns.str.strip()"
- "df.columns.str.lower()"
- "df.columns.str.replace()"

3. Cleaning Text Values

- "str.strip()"
- "str.lstrip()"
- "str.rstrip()"
- "str.lower()"
- "str.upper()"
- "str.title()"

4. Replacing Inconsistent Values

- "replace()"
- Replacing individual values
- Replacing multiple values using dictionaries
- Standardizing categorical data

5. Changing Data Types

- "astype()"
- "pd.to_numeric()"
- "errors="coerce""
- Understanding integer, float, and string data types

6. Practical Data Cleaning

Built a data-cleaning pipeline using a messy student dataset.

# Tasks included:

- Identifying and removing duplicates
- Cleaning column names
- Standardizing student names
- Cleaning department values
- Converting Age and Marks into integers
- Displaying the final cleaned DataFrame

# Key Learnings

- "duplicated()" identifies duplicate rows.
- "drop_duplicates()" removes duplicate rows.
- "str.strip()" removes unnecessary spaces.
- "replace()" standardizes inconsistent values.
- "astype()" converts data types.
- "pd.to_numeric()" converts values into numeric data.
- "errors="coerce"" converts invalid numeric values into NaN.

Status

Day 80 Completed