# Simple Async Crypto Portfolio Tracker

A simple cryptocurrency portfolio tracker with price alerts and async API integration.

## Features
- Track real-time prices for Bitcoin, Ethereum, and USDT via CoinGecko API
- Calculate total portfolio value in USD
- Set price alerts with > or < conditions
- Multiple notification channels (Telegram placeholders)
- Async/await architecture with aiohttp
- Colored logging for better readability (thx github:/idmp152)

## Tech Stack
- Python 3.10+
- Pydantic for data validation
- Asyncio + aiohttp for async operations
- Pytest for testing
- CoinGecko free API (demo key included)

## Installation

```bash
git clone <repo-url>
cd async-crypto-tracker
python -m venv venv
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The program will:

- Create a portfolio with default assets (0.5 BTC, 2 ETH, 1000 USDT)
- Calculate current portfolio value
- Start monitoring prices every 10 seconds
- Send notifications when price targets are hit

## Tetsing

```bash
ptw ./entities_tests.py -- -v
# or
pytest entities_tests.py -v
```