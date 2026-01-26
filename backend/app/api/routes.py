from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
import pandas as pd
from pathlib import Path


router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[2]
PROCESSED_DIR = BASE_DIR / "data" / "processed"

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.get("/portfolio/metrics")
def get_portfolio_metrics():
    df = pd.read_csv(PROCESSED_DIR / "portfolio_metrics.csv")

    # Convert all values to Python-native types
    records = df.to_dict(orient="records")

    # Explicitly clean NaN / inf values
    for row in records:
        for key, value in row.items():
            if pd.isna(value) or value in [float("inf"), float("-inf")]:
                row[key] = None

    return records


@router.get("/portfolio/contribution")
def get_asset_contribution():
    df = pd.read_csv(PROCESSED_DIR / "asset_contribution.csv")
    return df.to_dict(orient="records")

@router.get("/market/ohlc")
def get_ohlc_data():
    df = pd.read_csv(PROCESSED_DIR / "ohlc_5y.csv")
    return df.to_dict(orient="records")
