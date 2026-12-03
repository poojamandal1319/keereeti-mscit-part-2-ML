#pip install fastapi uvicorn scikit-learn
from fastapi import FastAPI
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
app, model = FastAPI(), DecisionTreeClassifier().fit(*load_iris(return_X_y=True))
@app.get("/predict")
def predict(f1: float, f2: float, f3: float, f4: float): return {"Prediction": int(model.predict([[f1, f2, f3, f4]])[0])}

#uvicorn 10:app --reload