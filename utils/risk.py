import numpy as np

def calculate_risk(df):
    returns = df['Close'].pct_change()
    volatility = returns.std()

    # Convert to float (important)
    volatility = float(volatility)

    if volatility < 0.01:
        return "Low"
    elif volatility < 0.02:
        return "Medium"
    else:
        return "High"