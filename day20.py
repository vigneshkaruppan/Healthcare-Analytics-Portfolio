from sklearn.linear_model import LogisticRegression
X = [[10], [30], [50] ,[20]]
y = [0, 1 , 1 , 0]
model = LogisticRegression()
model.fit(X,y)
prediction = model.predict([[20]])
print("Prediction (0=On Time, 1=Delayed):" , prediction)
if prediction[0] == 0:
    print("On Time")
else:
    print("Delayed")
test_data = [[15] , [35] , [60]]
pred = model.predict(test_data)
for p in pred:
    if p == 0:
        print("On Time")
    else:
        print("Delayed")    
patients = ["Ravi" , "Sita" , "John"]
tat_data = [[20] , [ 30] , [50]]
pred = model.predict(tat_data)
for i in range(len(patients)):
    status = "On Time"  if pred[i] == 0 else "Delayed"
    print(patients[i], "-" , tat_data[i][0], "hrs  " , status)        
     








