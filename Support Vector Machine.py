#pip install scikit-learn
from sklearn.svm import SVC

X = [[1,2], [2,3], [3,4], [4,5], [5,6]]
y = [0,0,1,1,1]

m = SVC()
m.fit(X, y)

print("Prediction:", m.predict([[3,4]]))