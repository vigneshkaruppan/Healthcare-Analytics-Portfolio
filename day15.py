
def predict_status(tat):
    if tat <= 24:
        return "On Time"
    else:
        return "Delayed"
tat_list = [10 , 20 , 30 , 40]
for tat in tat_list:
    result = predict_status(tat)
    print(tat, "hrs" , result)
patients = ["Ravi" , "Sita" , "John" , "Anu"]  
tat_list = [10 , 20 , 30 , 40]
for i in range(len(patients)):
    print(patients[i], "-", tat_list[i], "hrs " , predict_status(tat_list[i]))
tat = int(input("\nEnter  TAT:  "))
print("Result:" , predict_status(tat))
   
        