import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
def sigmoid(z):
    return 1/(1+np.exp(-z))
def logistic_regression(X,y,step=0.1,max_iter=5000):
    weights=np.zeros(X.shape[1])
    for _ in range(max_iter):
        h=sigmoid(np.dot(X,weights))
        weights-=step*(np.dot(X.T,h-y))/y.shape[0]
    return weights
iris=load_iris()
X=iris.data[:,:2]
y=(iris.target!=0)*1
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
sc=StandardScaler()
X_train=sc.fit_transform(X_train)
X_test=sc.transform(X_test)
weights=logistic_regression(X_train,y_train)
y_pred=sigmoid(np.dot(X_test,weights))>0.5
print(f'accuracy: {np.mean(y_pred==y_test)}')
plt.scatter(X_train[:,0],X_train[:,1],c=y_train)
plt.show()
