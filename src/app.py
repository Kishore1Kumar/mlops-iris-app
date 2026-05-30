import joblib
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Iris MLOps API")

model = joblib.load("models/model.pkl")


class IrisInput(BaseModel):
    features: list[float]


@app.get("/")
def home():
    return {
        "message": "Iris ML model API is running"
    }


@app.post("/predict")
def predict(data: IrisInput):
    prediction = model.predict([data.features])

    return {
        "prediction": int(prediction[0])
    }