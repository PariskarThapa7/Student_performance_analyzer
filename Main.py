import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from Student import Student

subjects = ["Math", "Science", "English"]


students = [
    Student("Pariskar", 1, {"Math": 80, "Science": 90, "English": 88}),
    Student("Ram", 2, {"Math": 70, "Science": 65, "English": 75}),
    Student("Shyam", 3, {"Math": 95, "Science": 85, "English": 92}),
]

df = pd.DataFrame([s.to_dict() for s in students])
print("\n Student Data Frame:\n", df)


total_marks = np.array(df["Total"])
print("\nClass Average:", np.mean(total_marks))
print("Highest Score:", np.max(total_marks))
print("Std Deviation:", np.std(total_marks))

plt.figure(figsize=(8, 5))
plt.bar(df["Name"], df["Total"])
plt.title("Total Marks of Students")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.grid(True)
plt.show()