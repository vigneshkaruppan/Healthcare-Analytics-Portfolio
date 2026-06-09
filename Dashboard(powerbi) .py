import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
data = {
    "Patient": ["Ravi" , "Sita" , "John" , "Anu" , "Kumar"],
    "Department": ["Bio " , "Bio" , "Hema" , "Bio" , "Hema"],
    "TAT": [20 , 30 , 50 , 10 , 28],
    "Status": [0 , 1 , 1 , 0 , 1]
}
df=pd.DataFrame(data)
print("\n-----Original Data-----")
print(df)
X= df[["TAT"]]
y = df["Status"]
model = LogisticRegression()
model.fit(X,y)
df["Prediction"] =model.predict(X)
df["Result"] =df["Prediction"].map({
    0: "On Time",
    1: "Delayed"
})
print("\n-----Prediction Results -----")
print(df[["Patient" , "Department" , "TAT" , "Result"]])
total = len(df)
on_time = (df["Prediction"] ==0).sum()
delayed = (df["Prediction"] == 1).sum()
delayed_percent = (delayed/ total) * 100
print("\n-----Dashboard Summary-----")
print("Total Samples :", total)
print("On Time        : ",on_time )
print("Delayed        :",delayed )
print("Delayed %       :",round(delayed_percent, 2))
critical = (df["TAT"] > 48).sum()
print("Critical Cases:" , critical)
dept_summary = df.groupby("Department")["TAT"].mean()
print("\n-----Avg TAT by Department ------")
print(dept_summary)
df.to_excel("lims_dashboard.xlsx" , index=False)
print("\nExcel report saved sucessfully")
df["Result"].value_counts().plot(kind="bar")
plt.title("On Time vs Delayed ")
plt.xlabel("Status")
plt.ylabel("Count")
plt.savefig("status_chart.png")
plt.show()
df["Result"].value_counts().plot(kind="pie", autopct='%1.1f%%')
plt.title("Status Distrubition")
plt.savefig("pie_chart.png")
plt.show()
plt.plot(df["TAT"], marker='o')
plt.title("TAT Trend")
plt.xlabel("Patient Index")
plt.ylabel("TAT")
plt.savefig("tat_trend.png")
plt.show()