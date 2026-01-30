from src.utils import get_contract_specs
import pandas as pd
import numpy as np


def compute_notional_exposure(df, symbol="NQ", contracts=1):
    """
    Compute notional exposure for a futures contract.
    """
    df = df.copy()
    specs = get_contract_specs(symbol)

    df["notional_usd"] = (
        df["close"] * specs["multiplier"] * contracts
    )

    return df


def compute_returns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["returns"] = df["close"].pct_change()
    return df


def compute_equity_curve(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["equity"] = (1 + df["returns"]).cumprod()
    return df


def compute_drawdown(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["peak"] = df["equity"].cummax()
    df["drawdown"] = (df["equity"] - df["peak"]) / df["peak"]
    return df


def compute_rolling_volatility(df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    df = df.copy()
    df["rolling_vol"] = df["returns"].rolling(window).std() * np.sqrt(window)
    return df


def summary_stats(df: pd.DataFrame) -> pd.DataFrame:
    stats = {
        "start_date": df["timestamp"].iloc[0],
        "end_date": df["timestamp"].iloc[-1],
        "total_return": df["equity"].iloc[-1] - 1,
        "max_drawdown": df["drawdown"].min(),
        "worst_bar": df["returns"].min(),
        "avg_volume": df["volume"].mean(),
    }

    return pd.DataFrame([stats])
