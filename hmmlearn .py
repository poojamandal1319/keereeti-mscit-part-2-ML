import numpy as np
from hmmlearn import hmm
X = np.array([[0.5], [1.0], [0.2], [4.0], [5.0], [4.5]])
model = hmm.GaussianHMM(n_components=2, n_iter=100, random_state=42)
model.fit(X)
print("Predicted States:", model.predict(X))