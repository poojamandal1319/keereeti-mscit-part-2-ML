#pip install numpy matplotlib
import numpy as np, matplotlib.pyplot as plt
prior = np.array([0.5, 0.5])
likelihood = np.array([0.9, 0.1])
posterior = (likelihood * prior) / np.sum(likelihood * prior)
print(f"Prior: {prior}\nPosterior: {posterior.round(3)}")
plt.bar(['Sick (Bimar)', 'Healthy (Theek)'], posterior, color=['red', 'green'])
plt.title('Bayesian Inference: Prior to Posterior Update'); plt.ylabel('Probability'); plt.show()