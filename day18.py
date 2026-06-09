import pandas as pd
data = {
    "Patient": ["Ravi" , "Sita" , "John" , "Anu"],
    "Test": ["CBC" , "LFT" , "RFT" , "CBC"],
    "TAT": [10 , 30 , 50 , 20]
}
df =pd.DataFrame(data)
print("----- Data -----")
print(df)
def predict_status(tat):
    if tat <= 24:
        return "On Time"
    else:
        return "Delayed"
df["Status"] = df["TAT"].apply(predict_status)   
print("\n----- With Status -----")
print(df) 
on_time = (df["Status"] == "On Time").sum()
delayed = (df["Status"] == "Delayed").sum()
print("\nOn Time:" , on_time)
print("Delayed:" , delayed)
test_summary = df.groupby("Test")["TAT"].mean()
print("\nAverage TAT by Test")
print(test_summary)
df["Department"] = ["Bio", "Bio" , "Hema" , "Bio"]
print(df)
delayed_cases = df[df["Status"] == "Delayed"]
print("\nDelayed Cases:")
print(delayed_cases)