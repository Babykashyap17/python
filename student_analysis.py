# import pandas as pd
# df = pd.read_csv("student_marks.csv")
# print(df.head(5))


# print(df.shape)
# print(df.info())
# print(df.isnull().sum())

# print(df[df.isnull().any(axis=1)])

# df["Subject 3"] = df["Subject 3"].fillna(df["Subject 3"]).mean()

# df["Subject 4"] = df["Subject 4"].fillna(df["Subject 4"]).mean()
# print(df.isnull().sum())

# print(df.columns)

# df["total_marks"] = df[["Subject 1","Subject 2","Subject 3","Subject 4"]].sum(axis=1)

# print(df[["Name","total_marks"]].head(10))

# df["percentage"] = df["total_marks"] / 4
# print(df[["Name","total_marks","percentage"]].head(10))

# def grade(p):
#     if p >= 90:
#         return"A"
#     elif p >= 80:
#         return "B"
#     elif p >=70:
#         return"C"
#     elif p >= 60:
#         return"D"
#     else:
#         return"fail"
# df["grade"] = df["percentage"].apply(grade)

# print(df[["Name","percentage","grade"]].head(10))

# print("passed students:",(df["percentage"] >=40).sum())

# print("failed students:",(df["percentage"] <40).sum())

# print("highest marks:",(df["total_marks"].max()))
# print("lowest marks:",(df["total_marks"].min()))

# print("class average:",df["percentage"].mean())

# df["rank"] = df["total_marks"].rank(ascending=False,method="min")
# print(df[["Name","total_marks","rank"]].sort_values("rank").head(10))

# print("Subject 1:", df["Subject 1"].mean())
# print("Subject 2:", df["Subject 2"].mean())
# print("Subject 3:", df["Subject 3"].mean())
# print("Subject 4:", df["Subject 4"].mean())

# print("Average Attendance:", df["Attendance"].mean())
# print("Highest Attendance:", df["Attendance"].max())
# print("Lowest Attendance:", df["Attendance"].min())

# topper = df.loc[df["total_marks"].idxmax()]

# print("Topper Name:", topper["Name"])
# print("Topper Marks:", topper["total_marks"])

# import matplotlib.pyplot as plt

# subjects = ["Subject 1", "Subject 2", "Subject 3", "Subject 4"]

# averages = [df[s].mean() for s in subjects]

# plt.bar(subjects, averages)
# plt.title("Subject Wise Average Marks")
# plt.xlabel("Subjects")
# plt.ylabel("Average Marks")
# plt.show()

# plt.bar(df["Name"], df["total_marks"])
# plt.title("Student Performance")
# plt.xlabel("Students")
# plt.ylabel("total marks")
# plt.xticks(rotation=45)
# plt.show()







# print("Total Students:", len(df))
# print("Class Average:", df["percentage"].mean())
# print("Highest Percentage:", df["percentage"].max())
# print("Lowest Percentage:", df["percentage"].min())
# print("Passed:", (df["percentage"] >= 40).sum())
# print("Failed:", (df["percentage"] < 40).sum())


df.to_csv("student_analysis_result.csv", index=False)

print("Project Completed Successfully!")

# textr










