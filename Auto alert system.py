import pandas as pd
import matplotlib.pyplot as plt
data ={
    "Patient": ["Ravi", "Sita" , "John" , "Anu" , "Kumar"],
    "Department": ["Bio" , "Bio" , "Hema" , "Bio" , "Hema"],
    "TAT": [20 , 30 , 50 ,10 , 28],
    "Status": ["On Time" , "Delayed" , "Delayed" ,"On Time" , "Delayed"]
}
df= pd.DataFrame(data)
status_count = df["Status"].value_counts()
print(status_count)
status_count.plot(kind="bar")
plt.title("On Time vs Delayed")
plt.xlabel("Status")
plt.ylabel("Count")
plt.show()
status_count.plot(kind="pie", autopct='%1.1f%%')
plt.title("Status Distrubution")
plt.show()
