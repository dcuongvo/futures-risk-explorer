import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def _break_on_gaps(df, value_col: str, expected_minutes: int = 15, gap_multiplier: float = 1.5):
    """
    Insert NaNs after time gaps so matplotlib doesn't draw straight lines across missing bars.
    """
    tmp = df[["timestamp", value_col]].copy()
    dt = tmp["timestamp"].diff()
    gap = dt > pd.Timedelta(minutes=expected_minutes * gap_multiplier)

    # set value to NaN at the first bar AFTER a gap (breaks the line)
    tmp.loc[gap, value_col] = float("nan")
    return tmp

def plot_price(df, output_dir="outputs"):
    Path(output_dir).mkdir(exist_ok=True)
    tmp = _break_on_gaps(df, "close", expected_minutes=15)

    plt.figure(figsize=(10, 4))
    plt.plot(tmp["timestamp"], tmp["close"])
    plt.title("NQ Futures Price (15m)")
    plt.xlabel("Time")
    plt.ylabel("Price")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/price.png")
    plt.close()



def plot_drawdown(df, output_dir="outputs"):
    Path(output_dir).mkdir(exist_ok=True)
    tmp = df.copy()
    tmp["drawdown_pct"] = tmp["drawdown"] * 100
    tmp = _break_on_gaps(tmp, "drawdown_pct", expected_minutes=15)

    plt.figure(figsize=(10, 4))
    plt.plot(tmp["timestamp"], tmp["drawdown_pct"])
    plt.title("Drawdown (%)")
    plt.xlabel("Time")
    plt.ylabel("Drawdown (%)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/drawdown.png")
    plt.close()



def plot_rolling_vol(df, output_dir="outputs"):
    Path(output_dir).mkdir(exist_ok=True)
    tmp = _break_on_gaps(df, "rolling_vol", expected_minutes=15)

    plt.figure(figsize=(10, 4))
    plt.plot(tmp["timestamp"], tmp["rolling_vol"])
    plt.title("Rolling Volatility (15m)")
    plt.xlabel("Time")
    plt.ylabel("Volatility")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/rolling_vol.png")
    plt.close()

