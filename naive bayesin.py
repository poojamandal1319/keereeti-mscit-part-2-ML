from sklearn.naive_bayes import GaussianNB

X = [[1,1], [1,0], [0,1], [0,0], [1,1]]
Y = ['Play', 'Play', 'No', 'No', 'Play']

m = GaussianNB()
m.fit(X, Y)

print("Prediction:", m.predict([[1,0]]))