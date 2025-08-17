import os
from alpha_vantage.timeseries import TimeSeries
from newsapi import NewsApiClient
from dotenv import load_dotenv

load_dotenv()

def get_stock_price(ticker: str) -> str:
    """
    Use this tool to get the current stock price for a given company ticker.
    The input to this tool should be a single stock ticker string.
    For example, 'AAPL' for Apple.
    """
    try:
        ts = TimeSeries(key=os.getenv("ALPHA_VANTAGE_API_KEY"), output_format='pandas')
        data, meta_data = ts.get_intraday(symbol=ticker, interval='1min', outputsize='compact')
        latest_price = data['4. close'].iloc[0]
        return f"The current stock price of {ticker} is ${latest_price:.2f}."
    except Exception as e:
        return f"Error fetching stock price for {ticker}: {e}. The ticker might be invalid."

def get_recent_news(company_name: str) -> str:
    """
    Use this tool to get the top 3 recent news headlines for a given company name.
    The input to this tool should be a single company name string.
    For example, 'NVIDIA' or 'Tesla'.
    """
    try:
        newsapi = NewsApiClient(api_key=os.getenv("NEWS_API_KEY"))
        top_headlines = newsapi.get_everything(q=company_name, language='en', sort_by='publishedAt', page_size=5)
        
        if top_headlines['totalResults'] == 0:
            return f"No recent news found for {company_name}."

        articles = top_headlines['articles'][:3] # Get top 3
        headlines = [f"Title: {a['title']}\nDescription: {a['description']}" for a in articles]
        return "Here are the top 3 recent headlines:\n\n" + "\n\n".join(headlines)
    except Exception as e:
        return f"Error fetching news for {company_name}: {e}."

if __name__ == '__main__':
    print("--- Testing Stock Price Tool ---")
    print(get_stock_price("MSFT")) 
    
    print("\n--- Testing News Tool ---")
    print(get_recent_news("Microsoft"))