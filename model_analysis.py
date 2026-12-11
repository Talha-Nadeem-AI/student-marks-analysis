
import pandas as pd

# Load student marks
data = pd.read_csv("students.csv")

# Calculate average marks
average_marks = data["Marks"].mean()

# Calculate highest and lowest marks
highest_marks = data["Marks"].max()
lowest_marks = data["Marks"].min()

# Display results
print("Student Marks Analysis")
print("----------------------")
print("Total Students:", len(data))
print("Average Marks:", average_marks)
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)

# Classify students as Pass or Fail
data["Result"] = data["Marks"].apply(
    lambda marks: "Pass" if marks >= 50 else "Fail"
)

print("\nStudent Results:")
print(data[["Name", "Marks", "Result"]])
