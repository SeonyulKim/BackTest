import pandas as pd


def sma(close, window):
    """단순이동평균"""
    return close.rolling(window).mean()


def ma_cross_signal(close, short=20, long=60):
    """이동평균 교차 시그널: 단기선 > 장기선이면 1(보유), 아니면 0(현금)"""
    short_ma = sma(close, short)
    long_ma = sma(close, long)
    signal = (short_ma > long_ma).astype(int)
    signal[long_ma.isna()] = 0  # 장기선이 아직 계산되지 않은 구간은 보유하지 않음
    return signal
