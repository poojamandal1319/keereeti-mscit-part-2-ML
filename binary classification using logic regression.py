#pip install matplotlib scikit-learn
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, RocCurveDisplay
X, y = load_breast_cancer(return_X_y=True); model = LogisticRegression(max_iter=5000).fit(X, y); p = model.predict(X)
print("Acc:", round(accuracy_score(y, p), 2), "Prec:", round(precision_score(y, p), 2), "Recall:", round(recall_score(y, p), 2))
RocCurveDisplay.from_estimator(model, X, y); plt.title('ROC Curve'); plt.show()