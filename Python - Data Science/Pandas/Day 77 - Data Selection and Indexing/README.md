## Day 77 — Pandas Data Selection and Indexing

# Overview

Learned how to select specific rows, columns, and individual values from Pandas DataFrames using different indexing techniques.

# Topics Covered

1. Column Selection

- Selecting a single column using "df["Column"]".
- Selecting multiple columns using "df[["Column1", "Column2"]]".
- Understanding the difference between Series and DataFrame.

2. Label-Based Indexing — "loc[]"

- Selecting rows using index labels.
- Selecting individual values using row and column labels.
- Selecting multiple rows and columns.
- Understanding inclusive slicing.

3. Position-Based Indexing — "iloc[]"

- Selecting rows using integer positions.
- Selecting individual values using row and column positions.
- Selecting multiple rows and columns.
- Using negative indexing to select the last row.
- Understanding exclusive slicing.

4. Custom Indexing

- Assigning custom index labels to a DataFrame.
- Selecting records using custom labels.
- Understanding the difference between index labels and row positions.

# Important Concepts

Method| Purpose
"df["Name"]"| Select one column
"df[["Name", "Marks"]]"| Select multiple columns
"df.loc[]"| Label-based selection
"df.iloc[]"| Position-based selection
"df.index"| Access or modify index labels

# Practical Work

- Created a student DataFrame.
- Selected individual and multiple columns.
- Retrieved specific student records.
- Selected individual values.
- Practiced row and column slicing.
- Applied custom indexing.
- Compared "loc[]" and "iloc[]".

# Key Learning

Understood how to efficiently access specific information from DataFrames using column selection, label-based indexing, and position-based indexing.

Status: Completed ✅