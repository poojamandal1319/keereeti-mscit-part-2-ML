#pip install numpy matplotlib scikit-learn
import numpy as np, matplotlib.pyplot as plt
from sklearn.linear_model import Ridge, Lasso, ElasticNet
X, y = np.random.randn(100, 10), np.random.randn(100)
models = [Ridge(alpha=1.0).fit(X, y), Lasso(alpha=0.1).fit(X, y), ElasticNet(alpha=0.1, l1_ratio=0.5).fit(X, y)]
for m, name, c in zip(models, ['Ridge', 'Lasso', 'ElasticNet'], ['r', 'g', 'b']): plt.plot(m.coef_, marker='o', label=name, color=c)
plt.title('Coefficients Comparison: Ridge vs Lasso vs ElasticNet'); plt.xlabel('Features'); plt.ylabel('Coefficient Value'); plt.legend(); plt.show()