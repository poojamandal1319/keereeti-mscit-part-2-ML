import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
df = pd.DataFrame({'Feature1':[1,2,1,5,6,7], 'Feature2':[1,1,2,5,6,5], 'Label':['A','A','A','B','B','B']}); df.to_csv('knn_data.csv', index=False)
data = pd.read_csv('knn_data.csv'); model = KNeighborsClassifier(n_neighbors=3).fit(data[['Feature1','Feature2']], data['Label'])
test_X, test_y = [[1.5, 1.5], [6, 6]], ['A', 'B']; preds = model.predict(test_X)
for i in range(len(test_X)): print(f"Test {test_X[i]} | Actual: {test_y[i]} | Predicted: {preds[i]} | {'Correct ' if test_y[i]==preds[i] else 'Wrong '}")