from fastapi import FastAPI
import joblib

app = FastAPI()

model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "Airline Sentiment Classifier API"}

@app.post("/predict")
def predict_sentiment(text: str):
    prediction = model.predict([text])[0]
    return {"sentiment": prediction}