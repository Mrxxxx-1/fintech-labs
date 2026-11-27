"""Data helpers for the FinTech labs.

load_prices() and load_ohlcv() try live Yahoo Finance data first. If Yahoo is
down, blocks the request, or a ticker comes back empty, they fall back to the
saved CSV snapshots in data/ (or on GitHub when running in Colab).
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

DATA_URL = "https://raw.githubusercontent.com/Mrxxxx-1/fintech-labs/main/data/{name}.csv"
OHLCV = ["Open", "High", "Low", "Close", "Volume"]
_LOCAL_DIRS = [Path(__file__).resolve().parent / "data", Path("data"), Path("../data")]


def _source(name):
    """Local CSV path if the repo is on disk, otherwise the GitHub URL."""
    for folder in _LOCAL_DIRS:
        path = folder / f"{name}.csv"
        if path.exists():
            return path
    return DATA_URL.format(name=name)


def _snapshot(ticker):
    print(f"{ticker}: using saved snapshot")
    try:
        return pd.read_csv(_source(ticker), index_col="Date", parse_dates=True)
    except Exception:
        raise ValueError(
            f"No data for {ticker!r}. Check the spelling (crypto looks like 'BTC-USD'), "
            "or Yahoo may be down and this ticker has no saved snapshot."
        ) from None


def _clean_index(frame):
    frame.index = pd.to_datetime(frame.index).tz_localize(None)
    frame.index.name = "Date"
    return frame.dropna(how="all")


def load_table(name):
    """Load a saved table from data/, e.g. load_table("companies")."""
    return pd.read_csv(_source(name))


def load_prices(tickers, start="2015-01-01", end=None, column="Close", offline=False):
    """Daily prices with one column per ticker and one row per date.

    tickers: "SPY" or ["SPY", "BTC-USD"]
    column:  "Open", "High", "Low", "Close" or "Volume"
    offline: True skips Yahoo and uses the saved snapshots only
    """
    if isinstance(tickers, str):
        tickers = [tickers]

    series = {}
    if not offline:
        try:
            live = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)
            if not live.empty:
                values = live[column]
                if isinstance(values, pd.Series):
                    values = values.to_frame(tickers[0])
                for ticker in tickers:
                    if ticker in values.columns and values[ticker].notna().any():
                        series[ticker] = values[ticker]
        except Exception as err:  # network errors, rate limits, API changes
            print(f"Live download failed ({type(err).__name__}); using saved data.")

    for ticker in tickers:
        if ticker not in series:
            series[ticker] = _snapshot(ticker)[column].loc[start:end]

    return _clean_index(pd.concat(series, axis=1)[tickers])


def load_ohlcv(ticker, start="2015-01-01", end=None, offline=False):
    """One ticker's daily Open, High, Low, Close and Volume (for candlestick charts)."""
    data = None
    if not offline:
        try:
            live = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
            if not live.empty:
                if isinstance(live.columns, pd.MultiIndex):
                    live = live.xs(ticker, axis=1, level=-1)
                if live["Close"].notna().any():
                    data = live[OHLCV]
        except Exception as err:
            print(f"Live download failed ({type(err).__name__}); using saved data.")

    if data is None:
        data = _snapshot(ticker)[OHLCV].loc[start:end]
    return _clean_index(data.copy())
