def classify(tat):
    if tat <= 24:
        return "On Time"
    else:
        return "Delayed"
print("----- Single Check -----")
print(classify(20))
print(classify(35))   
tat_list = [10 , 25 , 40 ,15]
print("\n----- Multiple Data-----")
for tat in tat_list:
    print(tat, "hrs  ", classify(tat))
patients = ["Ravi", "Sita", "John" , "Anu"]
tat_list = [10 , 25 , 40 , 15]
print("\n----- Patient Report-----")
for i in range(len(patients)):
    print(patients[i], "|" , tat_list[i], "hrs  ", classify(tat_list[i]))  
def classify(tat):
    if tat <= 24:
        return "On Time"
    elif tat <= 48:
        return "Delayed"
    else:
        return "Critical"
data= [10 , 30 , 60]
print("\n-----Multi-Level-----")
for tat in data:
    print(tat, "hrs  ", classify(tat))          
