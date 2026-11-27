"""Session 10 · Stock & Crypto Explorer (starter)

Run it from the repo folder:
    streamlit run apps/10-explorer/app.py
"""
import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # find fintech_data.py
from fintech_data import load_ohlcv  # noqa: E402

st.set_page_config(page_title="Stock & Crypto Explorer", page_icon="📈", layout="wide")
st.title("📈 Stock & Crypto Explorer")

# ---------------------------------------------------------------------------
# STEP 1 · DESCRIBE (no AI yet). Improve this plan before generating code.
# 1. Show a text box where the user types a ticker (default AAPL).
# 2. Show a date range picker in the sidebar.
# 3. Load OHLCV data with load_ohlcv(ticker, start, end).
#    If something goes wrong, show a friendly error instead of crashing.
# 4. Draw an interactive candlestick chart with Plotly (go.Candlestick).
#
# STEP 2 · GENERATE: paste your plan into an AI assistant, then put its code
# below this line. Tip: wrap the loading step in a function decorated with
# @st.cache_data so the app doesn't re-download on every click.
# ---------------------------------------------------------------------------

st.info("Your app goes here. Follow the DESCRIBE plan in `app.py`, then generate the code with AI.")
