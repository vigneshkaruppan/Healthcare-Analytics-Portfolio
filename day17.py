def predict_status(tat):
    if tat <= 24:
        return "On Time"
    else:
        return "Delayed"
patients= [{"name": "Ravi" , "test": "CBC", "tat": 10},
                {"name": "Sita" , "test": "LFT" , "tat":  30},
                {"name": "John" , "test": "RFT" , "tat": 50},
                {"name": "Anu", "test": "CBC" , "tat": 20}
                ]
print("----- Patient  Records -----")
for p in patients:
    status = predict_status(p["tat"])
    print(p["name"], "|" , p["test"], "|" , p["tat"], "hrs  ", status)
    on_time = 0
    delayed = 0
    for p in patients:
        status = predict_status(p["tat"])
        if status == "On Time":
            on_time += 1
        else:
            delayed += 1
    print("\nOn Time:" , on_time)
    print("Delayed:" , delayed)  
    new_patients = {"name": "Kumar" , "test": "LFT" , "tat": 28}
    patients.append(new_patients)
    name = input("Enter name:  ")
    test = input("Enter test:  ")
    tat = int(input("Enter TAT: "))
    patients.append({"name": name, "test": test, "tat": tat})      


    