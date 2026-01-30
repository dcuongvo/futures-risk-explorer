from src.fetch_data import load_price_data
from src.analyze import (
    compute_returns,
    compute_equity_curve,
    compute_drawdown,
    compute_rolling_volatility,
    compute_notional_exposure,
    summary_stats,
)
from src.plots import (
    plot_price,
    plot_drawdown,
    plot_rolling_vol,
)


def main():
    # Load data
    df = load_price_data("data/CME_NQ1_15m.csv")

    # Risk metrics
    df = compute_returns(df)
    df = compute_equity_curve(df)
    df = compute_drawdown(df)
    df = compute_rolling_volatility(df)
    df = compute_notional_exposure(df, symbol="NQ", contracts=1)

    # Summary output
    summary = summary_stats(df)
    summary.to_csv("outputs/summary.csv", index=False)

    # Plots
    plot_price(df)
    plot_drawdown(df)
    plot_rolling_vol(df)

    print("Pipeline completed successfully.")
    print(summary)


if __name__ == "__main__":
    main()
