from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import joblib
import numpy as np

from utils.data_loader import get_stock_data
from utils.technicals import add_technical_indicators
from utils.news_api import get_stock_news
from utils.sentiment import get_sentiment_score
from utils.risk import calculate_risk

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

model = joblib.load("models/stock_model.pkl")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/predict/{ticker}")
def predict(ticker: str):
    df = get_stock_data(ticker)
    df = add_technical_indicators(df)

    features = df[['rsi','macd','bb_high','bb_low']].iloc[-1]
    features = np.array(features).reshape(1,-1)

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][prediction]

    news = get_stock_news(ticker)
    sentiment = get_sentiment_score(news)
    risk = calculate_risk(df)

    return {
        "prediction": "BUY" if prediction==1 else "SELL",
        "confidence": round(probability*100,2),
        "sentiment": round(sentiment,3),
        "risk": risk
    }