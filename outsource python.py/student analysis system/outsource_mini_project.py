import pandas as pd
import matplotlib.pyplot as plt
import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Student"

ws.append(["Name","Math","Science","English","Computer"])
ws.append(["Shahid",89,89,78,97])
ws.append(["Sanchal",78,58,89,46])
ws.append(["Shorya",34,43,43,34])
ws.append(["Amit",78,69,79,56])
ws.append(["Raj",76,58,69,57])
ws.append(["Rohit",32,43,39,34])
ws.append(["Ravi",86,76,56,46])
ws.append(["Sagar",76,45,56,67])

wb.save("Student.xlsx")
print("Excel file is created succsesfully")

df = pd.read_excel("Student.xlsx")
print("Data uploaded")
print(df)

df["Average"] = df[["Math","Science","English","Computer"]].mean(axis=1)
print(df[["Name","Average"]])
df["Result"] = df["Average"].apply(lambda x:"Pass" if x >= 60 else "Fail")
print(df[["Name","Average","Result"]])

lowest = df.loc[df["Average"].idxmin()]
print(f"Lowest Average Score:{lowest['Name']} - {lowest['Average']}")
print(f"class Average Score: {df['Average'].mean():.2f}")

#bar chart for average scores
plt.figure(figsize=(10,6))
plt.bar(df["Name"], df["Average"])
plt.xlabel("Name")
plt.ylabel("Average Score")
plt.title("Student Average Scores")
plt.axhline(y=60, color='r', linestyle='--', label='Pass/Fail Threshold')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#Save results to a new Excel file
df.to_excel("Result.xlsx", index=False)
print("Analysis results saved to Result.xlsx")