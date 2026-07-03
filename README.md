# Binance Futures Testnet Trading Bot

## Description

A Python command-line trading bot that places MARKET and LIMIT orders on the Binance Futures Testnet.

## Features

- MARKET Orders
- LIMIT Orders
- BUY & SELL
- Input Validation
- Logging
- Exception Handling
- Command Line Interface (CLI)

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── test_connection.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configure API Keys

Create a `.env` file:

```env
API_KEY=your_api_key
SECRET_KEY=your_secret_key
```

## Run MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

## Assumptions

- Uses Binance Futures Testnet.
- Price is required only for LIMIT orders.
- Quantity must be greater than zero.