# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Marks(BaseModel):
    features: List[int]

@app.post("/predict")
def predict(data: Marks):
    marks = data.features
    avg = sum(marks) / len(marks)
    prediction = 1 if avg >= 40 else 0  # 1 = Pass, 0 = Fail
    return {"Prediction": prediction}
