from binance.exceptions import BinanceAPIException  # Catches Binance-specific errors
from bot.logging_config import setup_logger          # Our custom logger

logger = setup_logger("orders")                      # Logger for this file


def place_market_order(client, symbol: str, side: str, quantity: float) -> dict:
    # Log what we're about to do before sending to Binance
    logger.info(f"Placing MARKET {side} order | Symbol: {symbol} | Qty: {quantity}")

    try:
        # Send the market order to Binance Futures Testnet
        # Market order = execute immediately at current price, no price needed
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        # Log the important fields from Binance's response
        logger.info(
            f"MARKET order SUCCESS | "
            f"OrderId: {response.get('orderId')} | "
            f"Status: {response.get('status')} | "
            f"ExecutedQty: {response.get('executedQty')} | "
            f"AvgPrice: {response.get('avgPrice', 'N/A')}"
        )
        return response  # Send response back to cli.py for display

    except BinanceAPIException as e:
        # Log Binance error code and message then re-raise
        logger.error(f"MARKET order FAILED | Code: {e.status_code} | Message: {e.message}")
        raise

    except Exception as e:
        # Catch anything else — network issues, timeouts, etc.
        logger.error(f"Unexpected error placing MARKET order: {e}")
        raise


def place_limit_order(client, symbol: str, side: str, quantity: float, price: float) -> dict:
    # Log what we're about to do before sending to Binance
    logger.info(
        f"Placing LIMIT {side} order | Symbol: {symbol} | "
        f"Qty: {quantity} | Price: {price}"
    )

    try:
        # Send the limit order to Binance Futures Testnet
        # GTC = Good Till Cancelled — order stays open until filled or manually cancelled
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        # Log the important fields from Binance's response
        logger.info(
            f"LIMIT order SUCCESS | "
            f"OrderId: {response.get('orderId')} | "
            f"Status: {response.get('status')} | "
            f"Price: {response.get('price')} | "
            f"ExecutedQty: {response.get('executedQty')}"
        )
        return response

    except BinanceAPIException as e:
        logger.error(f"LIMIT order FAILED | Code: {e.status_code} | Message: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error placing LIMIT order: {e}")
        raise