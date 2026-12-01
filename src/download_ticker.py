import argparse
from pathlib import Path

import yfinance as yf

DATA_DIR = Path(__file__).parent.parent / "data"


def download_ticker(ticker, start="2020-01-01", end=None):
    df = yf.download(ticker, start=start, end=end, auto_adjust=True)
    if df.empty:
        raise ValueError(f"{ticker}: 데이터를 받지 못했습니다.")
    df.columns = df.columns.get_level_values(0)  # drop the MultiIndex for a single ticker

    first = df.index[0].strftime("%Y%m%d")
    last = df.index[-1].strftime("%Y%m%d")
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / f"{ticker.upper()}_{first}_{last}.csv"
    df.to_csv(path)
    print(f"저장 완료: {path} ({len(df)}행)")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="티커 데이터를 CSV로 다운로드")
    parser.add_argument("ticker", help="예: AAPL")
    parser.add_argument("--start", default="2020-01-01")
    parser.add_argument("--end", default=None, help="미지정 시 오늘까지")
    args = parser.parse_args()
    download_ticker(args.ticker, args.start, args.end)
