from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
X = [[10] , [20] , [30] , [50]]
y = [0 , 0 , 1 , 1]
model = LogisticRegression()
model.fit(X,y)
X_test = [[15] , [25] , [40]]
y_true = [0 , 1 , 1]
y_pred = model.predict(X_test)
print("Predicted:" , y_pred)
print("Actual    :" , y_true)
acc = accuracy_score(y_true, y_pred)
print("Accuracy:" , acc)
print("Accuracy %:" , acc*100)
patients = ["Ravi" , "Sita" , "John"]
for i in range(len(X_test)):
    status = "On Time" if y_pred[i] == 0 else "Delayed"
print(patients[i], "-" , X_test , [i][0], "hrs " , status)    