import matplotlib.pyplot as plt
subjects=["Maths", "Science", "English", "French", "Computing"]
marks=[89, 59, 90, 60, 70]
plt.plot(subjects, marks, "*-")
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()


