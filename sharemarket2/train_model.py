import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from utils.data_loader import get_stock_data
from utils.technicals import add_technical_indicators

def train():
    print("Downloading data...")
    df = get_stock_data("AAPL")
    df = add_technical_indicators(df)

    df['target'] = np.where(df['Close'].shift(-1) > df['Close'], 1, 0)
    df.dropna(inplace=True)

    X = df[['rsi', 'macd', 'bb_high', 'bb_low']]
    y = df['target']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))

    joblib.dump(model, "models/stock_model.pkl")
    print("Model saved!")

if __name__ == "__main__":
    train()