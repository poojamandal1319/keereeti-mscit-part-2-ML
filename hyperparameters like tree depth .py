#pip install matplotlib scikit-learn
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, plot_tree
X, y = load_iris(return_X_y=True); model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X, y)
plt.figure(figsize=(10, 6)); plot_tree(model, filled=True, feature_names=load_iris().feature_names); plt.show()