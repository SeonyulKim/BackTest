import pandas as pd


def sma(close, window):
    """Simple moving average"""
    return close.rolling(window).mean()


def ma_cross_signal(close, short=20, long=60):
    """MA cross signal: 1 (hold) if short MA > long MA, else 0 (cash)"""
    short_ma = sma(close, short)
    long_ma = sma(close, long)
    signal = (short_ma > long_ma).astype(int)
    signal[long_ma.isna()] = 0  # long MA not ready yet, so do not hold
    return signal