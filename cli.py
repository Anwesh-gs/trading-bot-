"""
cli.py — Main entry point. Run this file to place orders.

Examples:
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 80000
"""

import argparse                                        # Built-in library to handle CLI arguments
import sys                                             # Used to exit program cleanly on error

from bot.client import get_client                      # Creates Binance connection
from bot.validators import (                           # All input validation functions
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.orders import place_market_order, place_limit_order  # Order placement functions
from bot.logging_config import setup_logger            # Our custom logger

logger = setup_logger("cli")                           # Logger for CLI layer


def parse_args():
    # Define all arguments the user can pass from terminal
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )
    # These 4 are always required
    parser.add_argument("--symbol",   required=True,               help="e.g. BTCUSDT")
    parser.add_argument("--side",     required=True,               help="BUY or SELL")
    parser.add_argument("--type",     required=True,               help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True,  type=float,  help="Amount to trade")

    # Price is optional — only needed for LIMIT orders
    parser.add_argument("--price",    required=False, type=float,  default=None,
                        help="Limit price (only for LIMIT orders)")
    return parser.parse_args()


def print_order_summary(order_type, symbol, side, quantity, price=None):
    # Show user what order is about to be placed BEFORE sending to Binance
    print("\n" + "="*50)
    print("         ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"  Symbol    : {symbol}")
    print(f"  Side      : {side}")
    print(f"  Type      : {order_type}")
    print(f"  Quantity  : {quantity}")
    if price:
        print(f"  Price     : {price}")
    print("="*50 + "\n")


def print_order_response(response: dict):
    # Show user the key details from Binance's response AFTER order placed
    print("\n" + "="*50)
    print("         ORDER RESPONSE DETAILS")
    print("="*50)
    print(f"  Order ID      : {response.get('orderId', 'N/A')}")
    print(f"  Status        : {response.get('status', 'N/A')}")
    print(f"  Executed Qty  : {response.get('executedQty', 'N/A')}")
    print(f"  Avg Price     : {response.get('avgPrice', 'N/A')}")
    print(f"  Symbol        : {response.get('symbol', 'N/A')}")
    print(f"  Side          : {response.get('side', 'N/A')}")
    print(f"  Type          : {response.get('type', 'N/A')}")
    print("="*50)
    print("  ORDER PLACED SUCCESSFULLY!")
    print("="*50 + "\n")


def main():
    args = parse_args()                                # Get arguments from terminal

    logger.info("Trading bot started")
    logger.info(f"Input — symbol:{args.symbol} side:{args.side} "
                f"type:{args.type} qty:{args.quantity} price:{args.price}")

    try:
        # Validate every input before touching the API
        symbol     = validate_symbol(args.symbol)
        side       = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity   = validate_quantity(args.quantity)
        price      = validate_price(args.price, order_type)

        print_order_summary(order_type, symbol, side, quantity, price)  # Show summary

        client = get_client()                          # Connect to Binance Testnet

        # Call the right order function based on type
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        else:
            response = place_limit_order(client, symbol, side, quantity, price)

        print_order_response(response)                 # Show result to user

    except ValueError as e:
        # Bad input from user — show friendly message
        logger.error(f"Validation error: {e}")
        print(f"\n Input Error: {e}\n")
        sys.exit(1)

    except EnvironmentError as e:
        # Missing API keys in .env
        logger.error(f"Environment error: {e}")
        print(f"\n Setup Error: {e}\n")
        sys.exit(1)

    except Exception as e:
        # Any other error — API down, network issue, etc.
        logger.error(f"Order failed: {e}")
        print(f"\n Order Failed: {e}\n")
        sys.exit(1)


# Only run main() when this file is executed directly
if __name__ == "__main__":
    main()