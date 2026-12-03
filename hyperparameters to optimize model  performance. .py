#pip install scikit-learn
from sklearn.datasets import load_iris; from sklearn.model_selection import GridSearchCV, RandomizedSearchCV; from sklearn.svm import SVC
X, y = load_iris(return_X_y=True); p = {'C': [1, 10, 100], 'kernel': ['linear', 'rbf']}
print("Grid Best:", GridSearchCV(SVC(), p, cv=3).fit(X, y).best_params_)
print("Random Best:", RandomizedSearchCV(SVC(), p, cv=3, n_iter=4, random_state=42).fit(X, y).best_params_)