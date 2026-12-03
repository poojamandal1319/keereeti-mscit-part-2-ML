#pip install matplotlib scikit-learn pandas

import matplotlib.pyplot as plt, pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
d = load_diabetes(); model = Lasso(alpha=0.1).fit(d.data, d.target)
print(pd.DataFrame({'Feature': d.feature_names, 'Coefficient': model.coef_.round(2)}).to_string(index=False))
plt.bar(d.feature_names, model.coef_, color='blue'); plt.title('Feature Selection using Lasso'); plt.ylabel('Value'); plt.show()