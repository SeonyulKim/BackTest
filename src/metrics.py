def cagr(equity):
    years = (equity.index[-1] - equity.index[0]).days / 365.25
    if years <= 0:
        return float("nan")
    return equity.iloc[-1] ** (1 / years) - 1


def mdd(equity):
    return (equity / equity.cummax() - 1).min()


def sharpe(equity):
    # shortcut: risk-free rate 0, 252 trading days (not for 24/7 assets like crypto)
    r = equity.pct_change().dropna()
    std = r.std()
    if not std > 0:  # also catches NaN (fewer than 2 returns)
        return float("nan")
    return r.mean() / std * 252 ** 0.5
