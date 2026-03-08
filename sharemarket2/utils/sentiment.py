from textblob import TextBlob

def get_sentiment_score(headlines):
    total = 0
    for news in headlines:
        analysis = TextBlob(news)
        total += analysis.sentiment.polarity

    if len(headlines) == 0:
        return 0

    return total / len(headlines)