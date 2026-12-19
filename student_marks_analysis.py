# Store marks of five students in a dictionary
marks = {
    "Shifa": 65,
    "Sadiqa": 70,
    "Tasneem": 90,
    "Saniya": 95,
    "madiya": 80
}

# Calculate average marks
average = sum(marks.values()) / len(marks)

# Find highest and lowest marks
highest = max(marks.values())
lowest = min(marks.values())

# Display the results
print("Student Marks:", marks)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
