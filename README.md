# CRAWLSPACE — Market Intelligence Terminal

A dark, spider-themed market dashboard for XAUUSD (Gold) and BTCUSDT (Bitcoin), with selectable 1m / 5m / 15m / 30m / 1h / 4h chart intervals, TradingView technical studies (EMA, RSI, MACD), a scrolling SEC EDGAR feed, market snapshots, and an animated crawler.

## Publish on Render from GitHub

1. Extract the contents of this ZIP into the **root** of your `Crawlspace` GitHub repository. The repository root should contain `app.py`, `requirements.txt`, `render.yaml`, `README.md`, and the `static/` folder. Do not upload the ZIP as the only repository file.
2. Commit the extracted files to the `main` branch.
3. In Render, choose **New + → Web Service**, connect the `Crawlspace` repository, and use:
   - Runtime: Python
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
   - Plan: Free
4. Deploy. Render will provide the public `onrender.com` URL.

## Data sources and limitations

- Charts are embedded from TradingView. Chart symbols are OANDA:XAUUSD and BINANCE:BTCUSDT. The chart widget offers the six requested intervals and EMA, RSI, and MACD studies.
- The BTC quote uses Binance public market data.
- The gold quote uses Yahoo Finance's XAUUSD=X chart endpoint and may be delayed or unavailable at times.
- SEC headlines use the SEC EDGAR current-filings Atom feed. SEC access can be rate-limited; the backend identifies itself with a generic contact placeholder. Before public production use, replace the User-Agent contact in `app.py` with a real monitored contact email and follow SEC fair-access guidance.
- The displayed market bias is a simple BTC 24-hour momentum snapshot, not a tested strategy or an order recommendation. No trade execution is performed.
- External TradingView, Binance, Yahoo Finance, and SEC availability is outside this app's control. This app is not financial advice.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000.
