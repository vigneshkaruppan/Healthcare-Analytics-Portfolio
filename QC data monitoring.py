import pandas as pd
import matplotlib .pyplot as plt
from sklearn.linear_model import LinearRegression
data ={
    "Day":[1 , 2 , 3 , 4 , 5 , 6 , 7],
    "Samples": [50 , 60 , 55 , 70 , 65 , 80 , 75]
}
df = pd.DataFrame(data)
print("\n-----Dataset -----")
print(df)
X =df[["Day"]]
y=df["Samples"]
model = LinearRegression()
model.fit(X, y)
future_days = [[8],[9] , [10]]
pred = model.predict(future_days)
print("\n-----Prediction------")
for i in range(len(future_days)):
    print(
        "Day",
        future_days[i][0],
        "   Prediction Samples:",
        int(pred[i])
    )
print("\n-----Alerts-----")
for i in range(len(pred)):
    if pred[i] > 75:
        print(
            "High workload expected on Day",
            future_days[i][0]
        )
plt.scatter(df["Day"] , df["Samples"])
plt.plot(df["Day"], model.predict(X))
plt.title("Workload Prediction")
plt.xlabel("Day")
plt.ylabel("Samples")
plt.show()
qc_values = [100 , 102 , 98 , 110 , 95]
mean = sum(qc_values) / len(qc_values)
print("\nQC Mean:" , mean)
for q in qc_values:
    if q > 105 or q <95:
        print("QC Warning:" , q)
plt.savefig("Workload_chart.png")        


    