import pandas as pd

from indicators import ma_cross_signal
from select_file import select_file


def backtest(close, signal):
    """벡터화 백테스트

    오늘 종가로 계산한 시그널은 내일부터 적용한다 (shift(1)).
    그렇지 않으면 미래 정보를 쓰는 룩어헤드 바이어스가 생긴다.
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

    signal = ma_cross_signal(df["Close"], short=20, long=60)
    result = backtest(df["Close"], signal)

    print(f"Buy&Hold 누적수익률: {result['buy_hold'].iloc[-1] - 1:.2%}")
    print(f"전략 누적수익률:     {result['strategy'].iloc[-1] - 1:.2%}")


if __name__ == "__main__":
    main()
