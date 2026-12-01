import pandas as pd

from indicators import ma_cross_signal
from metrics import cagr, mdd, sharpe
from select_file import select_file


def backtest(close, signal):
    """Vectorized backtest

    A signal computed from today's close applies from tomorrow (shift(1)).
    Otherwise we use future data (look-ahead bias).
    """
    returns = close.pct_change().fillna(0)
    position = signal.shift(1).fillna(0)
    strategy_returns = position * returns

    return pd.DataFrame({
        "buy_hold": (1 + returns).cumprod(),
        "strategy": (1 + strategy_returns).cumprod(),
    })


def main():
    path = select_file()
    df = pd.read_csv(path, index_col=0, parse_dates=True)
    print(f"{path.name}: {len(df)}행, {df.index[0].date()} ~ {df.index[-1].date()}")

    signal = ma_cross_signal(df["Close"], short=10, long=50)
    result = backtest(df["Close"], signal)

    print(f"{'':12}{'Buy&Hold':>12}{'전략':>12}")
    rows = [
        ("누적수익률", lambda e: e.iloc[-1] - 1, ".2%"),
        ("CAGR", cagr, ".2%"),
        ("MDD", mdd, ".2%"),
        ("Sharpe", sharpe, ".2f"),
    ]
    for name, fn, fmt in rows:
        bh, st = fn(result["buy_hold"]), fn(result["strategy"])
        print(f"{name:12}{bh:>12{fmt}}{st:>12{fmt}}")


if __name__ == "__main__":
    main()
