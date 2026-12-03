import matplotlib.pyplot as plt

students = ["Ravi", "Sita", "Aman", "Bhavya"]
marks = [80, 90, 75, 95]

# Bar chart
plt.bar(students, marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Line chart
plt.plot(students, marks, marker="o")
plt.title("Marks Comparison")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.show()
