# Binance Futures Testnet Trading Bot

A Python CLI app that places Market and Limit orders on Binance Futures Testnet (USDT-M).

## Setup Steps

1. Clone or unzip the project
2. Create virtual environment:
   python -m venv venv
3. Activate it:
   Windows: venv\Scripts\activate
   Mac/Linux: source venv/bin/activate
4. Install dependencies:
   pip install -r requirements.txt
5. Add your API keys to .env:
   BINANCE_API_KEY=your_key_here
   BINANCE_API_SECRET=your_secret_here

## How to Run

### MARKET order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 80000

## Arguments
| Argument     | Required    | Description              |
|--------------|-------------|--------------------------|
| --symbol     | Yes         | e.g. BTCUSDT             |
| --side       | Yes         | BUY or SELL              |
| --type       | Yes         | MARKET or LIMIT          |
| --quantity   | Yes         | Amount to trade          |
| --price      | LIMIT only  | Target price             |

## Supported Symbols
BTCUSDT, ETHUSDT, BNBUSDT, SOLUSDT, XRPUSDT

## Logs
All activity is saved to: logs/trading_bot.log

## Assumptions
- Uses Binance Futures Testnet only (not real money)
- LIMIT orders use timeInForce=GTC (Good Till Cancelled)
- Testnet URL: https://testnet.binancefuture.com
- API keys loaded from .env using python-dotenv

## Error Handling
- Invalid symbol/side/type → clear error message
- Missing price for LIMIT → error message
- Binance API errors → logged with error code
- Missing API keys → setup error message
- Network failures → caught and logged

## Project Structure
trading_bot/
  bot/
    __init__.py         # Makes bot a Python package
    client.py           # Binance API client wrapper
    orders.py           # Market and Limit order logic
    validators.py       # Input validation
    logging_config.py   # Logging to file and terminal
  cli.py                # CLI entry point
  .env                  # API credentials
  requirements.txt      # Dependencies
  logs/
    trading_bot.log     # Auto-generated log file