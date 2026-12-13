# Day 83 - Merging and Joining in Pandas

# Topics Covered

1. Introduction to merging and joining.
2. Combining DataFrames using "pd.merge()".
3. Understanding different join types:
   - Inner Join
   - Left Join
   - Right Join
   - Outer Join
4. Combining DataFrames using "join()".
5. Understanding index-based joining.
6. Concatenating DataFrames using "pd.concat()".
7. Vertical and horizontal concatenation.
8. Using "ignore_index=True".

# Practical Work

- Merged student information and marks using Student_ID.
- Practiced all four join types.
- Observed how unmatched records produce NaN values.
- Joined DataFrames using custom indexes.
- Performed vertical and horizontal concatenation.
- Combined three DataFrames into one student database.

# Mini Project: Student Database

Created a final student database by merging three DataFrames:

1. Students information.
2. Student marks and grades.
3. Student attendance percentages.

# The final DataFrame contains:

- Student_ID
- Name
- Department
- Marks
- Grade
- Attendance_Percentage

# Key Learning

- "merge()" combines DataFrames using common columns or keys.
- "join()" matches indexes by default.
- Inner join keeps matching records.
- Left join preserves all left-side records.
- Right join preserves all right-side records.
- Outer join preserves all records from both DataFrames.
- "concat(axis=0)" combines vertically.
- "concat(axis=1)" combines horizontally.
- "ignore_index=True" creates a new continuous index.

Status: Completed