#pip install numpy matplotlib
import numpy as np, matplotlib.pyplot as plt
X = np.linspace(0, 10, 50); y = 2 * X + 1 + np.random.randn(50) * 1.5
plt.scatter(X, y, color='blue', s=15, label='Observed data')
plt.plot(X, 2 * X + 1, color='red', label='True line'); plt.legend(); plt.show()