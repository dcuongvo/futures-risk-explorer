import pandas as pd
from pathlib import Path


def load_price_data(csv_path: str) -> pd.DataFrame:
    """
    Load futures OHLCV data exported from TradingView.
    Handles common header variations by normalizing to lowercase.
    Expected after normalization: time, open, high, low, close, volume
    """
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Data file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    # Normalize column names: strip spaces + lowercase
    df.columns = [c.strip().lower() for c in df.columns]

    required_cols = {"time", "open", "high", "low", "close", "volume"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(
            f"CSV missing columns: {missing}. Found columns: {list(df.columns)}"
        )

    # Convert epoch seconds to datetime (TradingView export)
    df["timestamp"] = pd.to_datetime(df["time"], unit="s", utc=True)

    # Ensure numeric types (sometimes CSV loads as strings)
    for col in ["open", "high", "low", "close", "volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["timestamp", "open", "high", "low", "close"])
    df = df.sort_values("timestamp").reset_index(drop=True)

    return df
