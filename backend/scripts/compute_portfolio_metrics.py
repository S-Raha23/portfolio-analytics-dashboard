import pandas as pd
import numpy as np
from pathlib import Path

# =========================
# PATHS
# =========================
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# =========================
# LOAD DATA
# =========================
stocks_df = pd.read_csv(RAW_DIR / "stocks.csv")
portfolio_df = pd.read_csv(RAW_DIR / "portfolio.csv")
ohlc_df = pd.read_csv(PROCESSED_DIR / "ohlc_5y.csv", parse_dates=["date"])

# =========================
# PREPARE PRICE DATA
# =========================
prices = (
    ohlc_df
    .pivot(index="date", columns="ticker", values="adj_close")
    .sort_index()
)

# =========================
# DAILY RETURNS (ASSETS)
# =========================
asset_returns = prices.pct_change().dropna()

# =========================
# PORTFOLIO RETURNS (EQUAL-WEIGHT)
# =========================
weights = (
    portfolio_df
    .set_index("ticker")["weight"]
    .reindex(asset_returns.columns)
)

portfolio_returns = asset_returns.dot(weights)

# =========================
# PORTFOLIO VALUE
# =========================
initial_value = 100000  # assumed starting capital
portfolio_value = (1 + portfolio_returns).cumprod() * initial_value

# =========================
# CUMULATIVE RETURN
# =========================
cumulative_return = portfolio_value / initial_value - 1

# =========================
# VOLATILITY (ROLLING, ANNUALIZED)
# =========================
volatility = portfolio_returns.rolling(21).std() * np.sqrt(252)

# =========================
# DRAWDOWN
# =========================
rolling_max = portfolio_value.cummax()
drawdown = (portfolio_value - rolling_max) / rolling_max

# =========================
# ASSET CONTRIBUTION
# =========================
contribution_df = asset_returns.mul(weights, axis=1)
top_contributor = contribution_df.idxmax(axis=1)

# =========================
# SAVE PORTFOLIO METRICS
# =========================
portfolio_metrics = pd.DataFrame({
    "date": portfolio_value.index,
    "portfolio_value": portfolio_value.values,
    "daily_return": portfolio_returns.values,
    "cumulative_return": cumulative_return.values,
    "volatility": volatility.values,
    "drawdown": drawdown.values,
    "top_contributor": top_contributor.values
})

portfolio_metrics.to_csv(
    PROCESSED_DIR / "portfolio_metrics.csv",
    index=False
)

# =========================
# SAVE ASSET CONTRIBUTION
# =========================
contribution_long = (
    contribution_df
    .reset_index()
    .melt(id_vars="date", var_name="ticker", value_name="contribution")
)

contribution_long["weight"] = contribution_long["ticker"].map(weights)

contribution_long.to_csv(
    PROCESSED_DIR / "asset_contribution.csv",
    index=False
)

print("✅ Portfolio analytics computed successfully")
