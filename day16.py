def predict_status(tat):
    if tat <= 24:
        return "On Time"
    else:
        return "Delayed"
patients =["Ravi" , "Sita" , "John" , "Anu" , "Kumar"]
tat_list = [10 , 30 , 50 , 20 , 28]
print("----- Patient Results -----")
on_time = 0
delayed = 0
for i in range(len(patients)):
    status = predict_status(tat_list[i])
    print(patients[i], "-", tat_list[i], "hrs" , status)
    if status == "On Time":
        on_time += 1
    else:
        delayed += 1
        total = len(patients)
print("\n----- Summary -----")
print("Total:" , total)
print("On Time:" , on_time)
print("Delayed:" , delayed) 
delayed_percent = (delayed / total)*100
print("Delayed %:" , round(delayed_percent, 2)) 
def predict_status(tat):
    if tat <= 24:
        return "On Time"
    elif tat<= 24:
        return "Delayed"
    else:
        return "Critical"
tat = int(input("\nEnter TAT: "))
print("Result:" , predict_status(tat))    

    


    

  
       


        



     
