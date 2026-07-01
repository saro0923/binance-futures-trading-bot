# Binance Futures Trading Bot

A Python-based CLI trading bot that connects to the Binance Futures Testnet and allows users to place MARKET and LIMIT orders securely.

## Features

- Place BUY and SELL orders
- Supports MARKET orders
- Supports LIMIT orders
- Input validation for order parameters
- Error handling for invalid inputs and API issues
- Logging of orders and errors
- Secure API key management using environment variables
- Binance Futures Testnet integration

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── README.md
├── requirements.txt
├── .env
└── .gitignore
```

## Requirements

- Python 3.10+
- Binance Futures Testnet Account

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the root directory:

```env
API_KEY=your_binance_testnet_api_key
API_SECRET=your_binance_testnet_api_secret
```

## Binance Futures Testnet

This project uses Binance Futures Testnet for simulated trading.

Generate Testnet API credentials from Binance Demo Trading and update them in the `.env` file.

## Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Example:

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

Example:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

## Validation Examples

Invalid quantity:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity -1
```

Output:

```text
Validation Error: Quantity must be greater than 0
```

LIMIT order without price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001
```

Output:

```text
Validation Error: Price is required for LIMIT orders
```

## Logging

All order activity and errors are stored in:

```text
logs/trading_bot.log
```

Logged information includes:

- Order requests
- Order responses
- Validation errors
- API exceptions

## Assumptions

- User provides a valid Binance Futures Testnet API Key and Secret.
- Trading is performed only on Binance Futures Testnet.
- Symbol names follow Binance Futures naming conventions (e.g., BTCUSDT).

## Technologies Used

- Python
- Binance Futures API
- python-binance
- python-dotenv
- argparse
- logging

## Author

Saravanan S

Graduate in B.Tech Computer Science and Engineering (Artificial Intelligence & Machine Learning)

SRM Institute of Science and Technology, Tiruchirappalli
