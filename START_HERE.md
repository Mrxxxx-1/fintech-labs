# Welcome to your Codespace 👋

Everything is already installed. You only need the **Terminal** at the bottom of the screen.

## Run the Session 10 explorer

```bash
streamlit run apps/10-explorer/app.py
```

A preview of your app opens automatically. Every time you save `app.py`, click **Rerun** in the app to see your change.

## Stop the app

Click in the Terminal and press `Ctrl + C`.

## Save your work

Your Codespace keeps your files between sessions. To keep a permanent copy on GitHub, use the **Source Control** icon on the left: write a short message, then click **Commit** and **Sync**.

## If Yahoo Finance is blocked

Every lab can run on the saved data in `data/`. Pass `offline=True`:

```python
prices = load_prices(["SPY", "BTC-USD"], start="2020-01-01", offline=True)
```
