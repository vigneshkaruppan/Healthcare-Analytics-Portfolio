import pandas as pd
from sklearn.linear_model import LogisticRegression
data ={
    "Patients": ["Ravi", "Sita" , "John" , "Anu" , "Kumar"],
    "Department": ["Bio" , "Bio" , "Hema" , "Bio" , "Hema"],
    "TAT": [20 , 30 , 50 , 10 , 28],
    "Status": [0 , 1 , 1 , 0 , 1]
}
df = pd.DataFrame(data)
print(df)
X = df[["TAT"]]
y = df["Status"]
model = LogisticRegression()
model.fit(X,y)
df["Prediction"] = model.predict(X)
df["Result"] = df["Prediction"].map({0: "On Time" , 1: "Delayed"})
print("\n-----Patient Results-----")
print(df[["Patients" , "Department" , "TAT" , "Result"]])
total = len(df)
on_time =(df["Prediction"] == 0).sum()
delayed = (df["Prediction"] == 1).sum()
print("\n-----Summary -----")
print("Total Samples:" , total)
print("On Time:" , on_time)
print("Delayed:" , delayed)
delayed_percent = (delayed/total)*100
print("Delayed %:", round(delayed_percent, 2))
dept_summary = df.groupby("Department")["Prediction"].mean()
print("\n-----Department Deayed Ratio ------")
print(dept_summary)
print("\n===== LAB DASHBOARD =====")
print("Total Samples:" , total)
print("On Time       :" , on_time)
print("Delayed       :" , delayed)
print("Delayed %     :",  round(delayed_percent , 2), "%" )
df.to_excel("lab_dashboard_report.xlsx", index=False)
print("\nExcel report saved sucessfully")





