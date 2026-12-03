#pip install numpy matplotlib
#pip install tensorflow
import numpy as np, matplotlib.pyplot as plt
real = np.random.normal(2, 1.5, 500); fake = np.random.normal(2, 1.5, 500)
plt.hist(real, bins=30, alpha=0.6, label='Real', color='orange'); plt.hist(fake, bins=30, alpha=0.6, label='Generated', color='blue')
plt.title('Epoch 1000'); plt.legend(); plt.show()