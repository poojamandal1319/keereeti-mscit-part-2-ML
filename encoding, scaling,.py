#python -m pip install pandas scikit-learn

import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, Binarizer
df = pd.DataFrame({'Num': [10,20,30,40,50], 'Cat': ['Low','Medium','High','Medium','Low']})
df['Cat_Enc'] = LabelEncoder().fit_transform(df['Cat'])
df['Num_Scaled'] = StandardScaler().fit_transform(df[['Num']])
df['Num_Bin'] = Binarizer(threshold=25).fit_transform(df[['Num']])
print(df) # PDF wala exact table