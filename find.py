import csv

data = [['Sunny','Warm','Normal','Strong','Warm','Same','Yes'],
        ['Sunny','Warm','High','Strong','Warm','Same','Yes'],
        ['Rainy','Cold','High','Strong','Warm','Change','No'],
        ['Sunny','Warm','High','Strong','Cool','Change','Yes']]

with open('data.csv','w',newline='') as f: csv.writer(f).writerows([['Sky','AirTemp','Humidity','Wind','Water','Forecast','EnjoySport']]+data)
with open('data.csv') as f: rows = list(csv.reader(f))[1:]
h = None
for r in rows:
    if r[-1] == 'Yes': h = r[:-1] if h is None else [h[i] if h[i] == r[i] else '?' for i in range(6)]
print("Final Hypothesis:", h)