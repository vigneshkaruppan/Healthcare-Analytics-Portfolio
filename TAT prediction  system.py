import pandas as pd
from sklearn.linear_model import LogisticRegression
data ={
    "Patient": ["Ravi" , "Sita" , "John" , "Anu" , "Kumar"],
    "TAT" :[20 , 30 , 50 , 10 , 28],
    "Status": [0 , 1 , 1 ,0 , 1]
}
df =pd.DataFrame(data)
print(df)
X = df[["TAT"]]
y = df["Status"]
model = LogisticRegression()
model.fit(X, y)
patients = ["Arun" , "Divya" , "Mani"]
tat_values = [[18] , [26] , [45]]
pred = model.predict(tat_values)
print("\n-----Prediction Results -----")
for i in range(len(patients)):
    status = "On Time" if pred[i] == 0 else "delayed"
    print(patients[i], "-" , tat_values[i][0], "hrs  ", status)  
tat = int(input("\nEnter TAT:  "))
result = model.predict([[tat]])  
if result[0] == 0:
    print("Result: On Time")
else:
   print("Results:  Delayed") 
count = 0
for p in pred:
    if p == 1:
        count += 1
print("Total Delayed:" , count)               
