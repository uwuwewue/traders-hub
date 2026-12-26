# Trader's Hub

Minimalist desktop application for tracking crypto & futures investments and maintaining a trading journal.

## Features
* **Live Price Checker** – quick market quotes for `BTC`, `ETH`, `NQ`, `ES`, and `GC` via Yahoo Finance (`yfinance`).
* **Portfolio Tracker** – logs holdings in a local SQLite database and calculates total invested capital along with live Profit / Loss (`$` and `%`).
* **Trade Journal** – records closed Long/Short positions with P&L results and notes.
* **Stats Dashboard** – automatically summarizes Total Trades, Win Rate, and Net P&L.

## Tech Stack
* **Python 3**
* **CustomTkinter** (GUI)
* **SQLite3** (local database)
* **yfinance** (live market data)

## Run Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   python app.py
   ```