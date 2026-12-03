from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
X, y = load_iris(return_X_y=True)
print("Scores:", cross_val_score(DecisionTreeClassifier(), X, y, cv=StratifiedKFold(5)))