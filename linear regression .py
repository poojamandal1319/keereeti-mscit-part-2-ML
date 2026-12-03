#pip install scikit-learn

from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

X = [[1],[2],[3],[4],[5]]
y = [2,4,6,8,10]

m = LinearRegression().fit(X,y)
p = m.predict(X)
print("Coefficient:",m.coef_)
print("Prediction:",p)
print("R2:",r2_score(y,p),"MSE:",mean_squared_error(y,p))