import numpy as np
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt
X=load_iris().data
def kmeans(X,k):
    centroids=X[np.random.choice(X.shape[0],k,replace=False)]
    for _ in range(100):
        distance=np.linalg.norm(X[:,None]-centroids,axis=2)
        labels=np.argmin(distance,axis=1)
        centroids=np.array([X[labels==i].mean(axis=0)for i in range(k)])
    return centroids,labels
centroids,labels=kmeans(X,3)
colors=['r','g','b']
for i in range(3):
    plt.scatter(X[labels==i,0],X[labels==i,1],c=colors[i],label=f'cluster{i+1}')
plt.scatter(centroids[:,0],centroids[:,1],c='black',marker='x',label='centroids')
plt.legend()
plt.show()
