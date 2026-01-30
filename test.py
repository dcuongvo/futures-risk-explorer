from src.fetch_data import load_price_data
from src.analyze import *
from src.plots import *

df = load_price_data("data/CME_NQ1_15m.csv")

df = compute_returns(df)
df = compute_equity_curve(df)
df = compute_drawdown(df)
df = compute_rolling_volatility(df)
df = compute_notional_exposure(df, symbol="NQ", contracts=1)

summary = summary_stats(df)
summary.to_csv("outputs/summary.csv", index=False)

plot_price(df)
plot_drawdown(df)
plot_rolling_vol(df)

print(summary)
