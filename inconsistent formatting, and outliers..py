#python -m pip install pandas
#pip install pandas

import pandas as pd
df = pd.DataFrame({'ID': [1,2,3,4,5,6], 'Age': [25.0,35.0,45.0,35.0,28.0,None], 'Income': [50000,70000,120000,85000,85000,95000]})
df['Age'] = df['Age'].fillna(df['Age'].mean()) # Missing value
Q1, Q3 = df['Income'].quantile([0.25, 0.75]); 
IQR = Q3 - Q1 # Outliers
df_clean = df[(df['Income'] >= Q1-1.5*IQR) & (df['Income'] <= Q3+1.5*IQR)]
print(df_clean.head()) # PDF jaisa text output