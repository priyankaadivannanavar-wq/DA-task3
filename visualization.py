import pandas as pd
import matplotlib.pyplot as plt

# Read the Excel file
df = pd.read_excel("students.xlsx")

# Display the data
print("Student Data")
print(df)

# ---------------------------
# BAR CHART
# ---------------------------
plt.figure(figsize=(6,4))
plt.bar(df["Name"], df["Marks"], color="blue")
plt.title("Student Marks - Bar Chart")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.grid(True)
plt.savefig("bar_chart.png")
plt.show()

# ---------------------------
# LINE CHART
# ---------------------------
plt.figure(figsize=(6,4))
plt.plot(df["Name"], df["Marks"], marker="o", color="green")
plt.title("Student Marks - Line Chart")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.grid(True)
plt.savefig("line_chart.png")
plt.show()

# ---------------------------
# PIE CHART
# ---------------------------
plt.figure(figsize=(6,6))
plt.pie(
    df["Marks"],
    labels=df["Name"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Student Marks - Pie Chart")
plt.savefig("pie_chart.png")
plt.show()

# ---------------------------
# HISTOGRAM
# ---------------------------
plt.figure(figsize=(6,4))
plt.hist(df["Marks"], bins=5)
plt.title("Student Marks - Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.grid(True)
plt.savefig("histogram.png")
plt.show()

print("\nVisualization Completed Successfully!")
print("The following files are created:")
print("bar_chart.png")
print("line_chart.png")
print("pie_chart.png")
print("histogram.png")