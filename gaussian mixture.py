#pip install numpy matplotlib scikit-learn
import numpy as np, matplotlib.pyplot as plt
from sklearn.mixture import GaussianMixture
X = np.vstack([np.random.randn(100, 2) + [-5, -5], np.random.randn(100, 2) + [-2, 9], np.random.randn(100, 2) + [4, 2]]) # 3 clusters data
m = GaussianMixture(n_components=3, random_state=42).fit(X)
plt.scatter(X[:, 0], X[:, 1], c='black', s=20); plt.scatter(m.means_[:, 0], m.means_[:, 1], c='red', marker='o', s=500, alpha=0.7); plt.title('Gaussian Mixture Model Components (Density Estimation)'); plt.xlabel('Feature 1'); plt.ylabel('Feature 2'); plt.show()