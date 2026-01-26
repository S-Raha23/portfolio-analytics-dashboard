import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path

# =========================
# PATH SETUP
# =========================
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# =========================
# CONFIG
# =========================
TICKERS = [
    ("AAPL", "Apple Inc", "Technology", "NASDAQ", "USD"),
    ("MSFT", "Microsoft Corp", "Technology", "NASDAQ", "USD"),
    ("GOOGL", "Alphabet Inc", "Technology", "NASDAQ", "USD"),
    ("AMZN", "Amazon.com Inc", "Consumer Discretionary", "NASDAQ", "USD"),
    ("META", "Meta Platforms Inc", "Technology", "NASDAQ", "USD"),
    ("NVDA", "NVIDIA Corp", "Technology", "NASDAQ", "USD"),
    ("TSLA", "Tesla Inc", "Consumer Discretionary", "NASDAQ", "USD"),
    ("JPM", "JPMorgan Chase & Co", "Financials", "NYSE", "USD"),
    ("JNJ", "Johnson & Johnson", "Healthcare", "NYSE", "USD"),
    ("SPY", "SPDR S&P 500 ETF", "Index", "NYSE", "USD")
]


START_DATE = (datetime.today() - timedelta(days=5*365)).strftime("%Y-%m-%d")
END_DATE = datetime.today().strftime("%Y-%m-%d")

# =========================
# 1️⃣ CREATE stocks.csv
# =========================
stocks_df = pd.DataFrame(TICKERS, columns=[
    "ticker", "name", "sector", "exchange", "currency"
])

stocks_df.to_csv(RAW_DIR / "stocks.csv", index=False)

# =========================
# 2️⃣ CREATE portfolio.csv (equal-weight)
# =========================
weight = round(1 / len(TICKERS), 4)

portfolio_df = pd.DataFrame({
    "ticker": stocks_df["ticker"],
    "weight": [weight] * len(TICKERS),
    "allocation_type": ["equal"] * len(TICKERS)
})

portfolio_df.to_csv(RAW_DIR / "portfolio.csv", index=False)

# =========================
# 3️⃣ FETCH OHLC DATA
# =========================
ohlc_frames = []

for ticker, *_ in TICKERS:
    df = yf.download(ticker, start=START_DATE, end=END_DATE, progress=False)

    # Handle MultiIndex columns (yfinance issue)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.reset_index(inplace=True)

    # Standardize column names
    df = df.rename(columns={
        "Date": "date",
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Adj Close": "adj_close",
        "Volume": "volume"
    })

    # If adj_close does not exist, fallback to close
    if "adj_close" not in df.columns:
        df["adj_close"] = df["close"]

    df["ticker"] = ticker

    df = df[[
        "date",
        "ticker",
        "open",
        "high",
        "low",
        "close",
        "adj_close",
        "volume"
    ]]

    ohlc_frames.append(df)

ohlc_df = pd.concat(ohlc_frames, ignore_index=True)
ohlc_df.to_csv(PROCESSED_DIR / "ohlc_5y.csv", index=False)

# =========================
# 4️⃣ CREATE EMPTY METRICS FILES
# =========================
pd.DataFrame(columns=[
    "date", "portfolio_value", "daily_return",
    "cumulative_return", "volatility",
    "drawdown", "top_contributor"
]).to_csv(PROCESSED_DIR / "portfolio_metrics.csv", index=False)

pd.DataFrame(columns=[
    "date", "ticker", "weight", "contribution"
]).to_csv(PROCESSED_DIR / "asset_contribution.csv", index=False)

print("✅ All CSV files created successfully")
