#python -m pip install seaborn matplotlib

import seaborn as sns, matplotlib.pyplot as plt
df = sns.load_dataset("iris")

print(df.describe())  # <--- YEH LINE ADD KAREIN (Isse PDF wala table aayega)

sns.boxplot(x=df['petal_length'], color='green'); plt.show() # Graph 1
sns.kdeplot(df['sepal_width'], fill=True, color='red'); plt.show() # Graph 2
sns.scatterplot(x='sepal_length', y='sepal_width', data=df, hue='species'); plt.show() # Graph 3
sns.pairplot(df, hue='species'); plt.show() # Graph 4