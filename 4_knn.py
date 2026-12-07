import numpy as np
from sklearn.datasets import load_iris
from sklearn.metrics import confusion_matrix,classification_report
from sklearn.model_selection import train_test_split
iris=load_iris()
x_train,x_test,y_train,y_test=train_test_split(iris.data,iris.target,test_size=0.3,random_state=1)
def distance(a,b):
    total=0
    for i in range(4):
        diff=a[i]-b[i]
        total+=diff*diff
    return np.sqrt(total)
def predict(x):
    n=len(x_train)
    d=[0]*n
    for i in range(n):
        d[i]=distance(x,x_train[i])
    order=np.argsort(d)
    votes=[0,0,0]
    for i in range(3):
        votes[y_train[order[i]]]+=1
    return np.argmax(votes)
m=len(x_test)
y_predict=[0]*m
count=0
for i in range(m):
    y_predict[i]=predict(x_test[i])
    if(y_predict[i]==y_test[i]):
        count+=1
print(f"accuracy: {count/m}")
print(confusion_matrix(y_test,y_predict))
print(classification_report(y_test,y_predict))
