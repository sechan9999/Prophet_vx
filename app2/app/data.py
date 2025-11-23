import os
import pandas as pd
from datetime import datetime, timedelta

# NOTE:
# This module uses yfinance to fetch historical prices and basic info.
# For the MVP (1-week), keep things simple:
# - A CSV 'nasdaq_top100.csv' contains the tickers to consider.
# - We compute 5-trading-day percentage change and return tickers with positive change.
#
# In production: add rate-limit handling, retries, alternate data sources, and a scheduled
# update job.

TICKERS_CSV = os.path.join(os.path.dirname(__file__), '..', 'nasdaq_top100.csv')
CACHE_DIR = os.path.join(os.path.dirname(__file__), '..', 'cache')
os.makedirs(CACHE_DIR, exist_ok=True)

def load_tickers():
    """Load tickers from CSV. CSV should have columns: ticker,name"""
    if not os.path.exists(TICKERS_CSV):
        # Minimal default list (few tickers) to allow local run without full CSV.
        return [
            {'ticker': 'AAPL', 'name': 'Apple Inc.'},
            {'ticker': 'MSFT', 'name': 'Microsoft Corporation'},
            {'ticker': 'AMZN', 'name': 'Amazon.com, Inc.'},
            {'ticker': 'NVDA', 'name': 'NVIDIA Corporation'},
            {'ticker': 'TSLA', 'name': 'Tesla, Inc.'},
        ]
    df = pd.read_csv(TICKERS_CSV)
    return df.to_dict(orient='records')

def get_historical(ticker, period_days=30):
    """Fetch historical OHLCV for a ticker.
    This uses yfinance. If yfinance is unavailable, raise an informative error.
    """
    try:
        import yfinance as yf
    except Exception as e:
        raise RuntimeError("yfinance is required to fetch market data. Install it with 'uv add yfinance' or pip.") from e

    end = datetime.utcnow().date()
    start = end - timedelta(days=period_days*2)  # buffer calendar days for weekends
    # use yfinance download (pandas DataFrame)
    df = yf.download(ticker, start=start.isoformat(), end=end.isoformat(), progress=False)
    if df.empty:
        return df
    df = df.dropna()
    return df

def pct_change_over_n_days(df, n=5):
    """Calculate percent change from n trading days ago to latest close."""
    if df is None or df.empty:
        return None
    # Ensure we have enough rows
    if len(df) < n:
        return None
    # Use the last n rows (most recent)
    closes = df['Close'].iloc[-n:]
    first = closes.iloc[0]
    last = closes.iloc[-1]
    pct = (last / first - 1) * 100.0
    return round(pct, 2)

def get_filtered_stocks(n_days=5):
    """Return list of stock dicts from tickers that show positive pct change over n_days."""
    tickers = load_tickers()
    results = []
    for t in tickers:
        ticker = t['ticker']
        try:
            df = get_historical(ticker, period_days=30)
        except Exception as e:
            # on error, skip ticker but include a note
            results.append({'ticker': ticker, 'name': t.get('name',''), 'pct_change_5d': None, 'error': str(e)})
            continue
        pct = pct_change_over_n_days(df, n=n_days)
        # get market cap if possible
        market_cap = None
        try:
            import yfinance as yf
            info = yf.Ticker(ticker).info
            market_cap = info.get('marketCap')
        except Exception:
            market_cap = None
        results.append({
            'ticker': ticker,
            'name': t.get('name',''),
            'pct_change_5d': pct,
            'market_cap': market_cap
        })
    # Filter: only positive pct and not None
    filtered = [r for r in results if (r.get('pct_change_5d') is not None and r.get('pct_change_5d') > 0)]
    # Sort descending by pct_change_5d
    filtered = sorted(filtered, key=lambda x: x['pct_change_5d'], reverse=True)
    return filtered

def get_stock_info(ticker):
    """Return a small info dict for the stock (name, market_cap, sector)."
    try:
        import yfinance as yf
    except Exception:
        return {'ticker': ticker}
    try:
        info = yf.Ticker(ticker).info
        return {
            'ticker': ticker,
            'longName': info.get('longName'),
            'marketCap': info.get('marketCap'),
            'sector': info.get('sector'),
            'previousClose': info.get('previousClose'),
        }
    except Exception:
        return {'ticker': ticker}

def get_stock_chart_html(ticker, period_days=30):
    """Return a Plotly HTML div string for embedding a candlestick chart.
    If Plotly is not available, return an empty string and a message.
    """
    try:
        import plotly.graph_objects as go
    except Exception:
        return "<p>Plotly required to render charts.</p>"

    df = get_historical(ticker, period_days=period_days)
    if df is None or df.empty:
        return f"<p>No historical data for {ticker}.</p>"

    fig = go.Figure(data=[go.Candlestick(x=df.index,
                                         open=df['Open'],
                                         high=df['High'],
                                         low=df['Low'],
                                         close=df['Close'])])
    fig.update_layout(title=f"{ticker} - Last {period_days} days", xaxis_rangeslider_visible=False, height=500)
    # Return div (no external assets) using plotly's to_html
    return fig.to_html(full_html=False, include_plotlyjs='cdn')
