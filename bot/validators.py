from bot.logging_config import setup_logger   # Import our custom logger

logger = setup_logger("validators")           # Create logger for this file

# Only these trading pairs are allowed
VALID_SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]
VALID_SIDES = ["BUY", "SELL"]                 # Only BUY or SELL allowed
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]       # Only these two order types


def validate_symbol(symbol: str) -> str:
    # Convert to uppercase so 'btcusdt' works same as 'BTCUSDT'
    symbol = symbol.upper()
    if symbol not in VALID_SYMBOLS:           # Reject if not in allowed list
        logger.error(f"Invalid symbol: {symbol}")
        raise ValueError(f"Invalid symbol '{symbol}'. Choose from: {VALID_SYMBOLS}")
    logger.debug(f"Symbol validated: {symbol}")
    return symbol


def validate_side(side: str) -> str:
    side = side.upper()                       # Normalize to uppercase
    if side not in VALID_SIDES:
        logger.error(f"Invalid side: {side}")
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")
    logger.debug(f"Side validated: {side}")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()           # Normalize to uppercase
    if order_type not in VALID_ORDER_TYPES:
        logger.error(f"Invalid order type: {order_type}")
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT.")
    logger.debug(f"Order type validated: {order_type}")
    return order_type


def validate_quantity(quantity: float) -> float:
    # Quantity must be a positive number, can't trade 0 or negative
    if quantity <= 0:
        logger.error(f"Invalid quantity: {quantity}")
        raise ValueError(f"Quantity must be greater than 0. Got: {quantity}")
    logger.debug(f"Quantity validated: {quantity}")
    return quantity


def validate_price(price: float, order_type: str) -> float:
    if order_type == "LIMIT":
        # Price is mandatory for LIMIT orders — you're setting a target price
        if price is None or price <= 0:
            logger.error(f"Price required for LIMIT order. Got: {price}")
            raise ValueError("Price must be a positive number for LIMIT orders.")
        logger.debug(f"Price validated: {price}")
        return price
    # MARKET orders don't need a price — exchange uses current market price
    return None