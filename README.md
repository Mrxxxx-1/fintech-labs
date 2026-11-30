# FinTech Labs

Hands-on labs for the **Mindset-First FinTech & Investing** course. No installation needed: everything runs in your browser.

## Labs 1–4 · Google Colab

Click a badge, then **File → Save a copy in Drive** so your work is saved to your own Google account.

| # | Lab | Open |
|---|-----|------|
| 1 | Build a Digital Ledger | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mrxxxx-1/fintech-labs/blob/main/notebooks/lab1-digital-ledger.ipynb) |
| 2 | Market vs. Mattress | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mrxxxx-1/fintech-labs/blob/main/notebooks/lab2-market-vs-mattress.ipynb) |
| 3 | Crypto vs. Stocks: Volatility | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mrxxxx-1/fintech-labs/blob/main/notebooks/lab3-crypto-volatility.ipynb) |
| 4 | Crashes and Recovery | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mrxxxx-1/fintech-labs/blob/main/notebooks/lab4-crashes-and-recovery.ipynb) |

## Lab 5 and projects · GitHub Codespaces

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Mrxxxx-1/fintech-labs?quickstart=1)

You need a free GitHub account. The first launch takes about two minutes while packages install; after that it opens in seconds. Follow `START_HERE.md` inside the Codespace.

## Prefer your own computer?

```bash
git clone https://github.com/Mrxxxx-1/fintech-labs.git
cd fintech-labs
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab                                   # Labs 1–4
streamlit run apps/10-explorer/app.py         # Lab 5
```

## When Yahoo Finance is blocked

`load_prices()` and `load_ohlcv()` fall back to saved snapshots in [`data/`](data/) automatically. To skip Yahoo entirely, pass `offline=True`.

| File | Contents |
|------|----------|
| `data/<TICKER>.csv` | Daily OHLCV since 1999 (or first trading day) for SPY, QQQ, TLT, AGG, AAPL, NVDA, MSFT, GOOGL, NFLX, BTC-USD, ETH-USD |
| `data/companies.csv` | Price and shares outstanding for 25 large companies |
| `data/business_models.csv` | Latest annual revenue and cost of revenue for 10 tech companies |

Snapshots taken 2026-11-27 from Yahoo Finance, for education only. Not investment advice.

## License

Code in this repo is © 2026 Mingrui Xu under the [MIT License](LICENSE).

The price snapshots in `data/` come from Yahoo Finance and are **not** covered by the MIT License; they are included for education only. The course lessons are a separate project under [CC BY-NC-SA 4.0](https://github.com/Mrxxxx-1/Fintech1).
