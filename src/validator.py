from src.logger import logger

def validate_symbol(symbol):
    """Simple check if symbol is valid string."""
    if not isinstance(symbol, str) or len(symbol) < 4:
        logger.error(f"Invalid symbol: {symbol}")
        raise ValueError("Invalid symbol format (e.g., BTCUSDT expected).")
    return symbol.upper()

def validate_quantity(quantity):
    """Check if quantity is positive float."""
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError
        return qty
    except ValueError:
        logger.error(f"Invalid quantity: {quantity}")
        raise ValueError("Quantity must be a positive number.")

def validate_price(price):
    """Check if price is positive float."""
    try:
        p = float(price)
        if p <= 0:
            raise ValueError
        return p
    except ValueError:
        logger.error(f"Invalid price: {price}")
        raise ValueError("Price must be a positive number.")

def validate_side(side):
    """Check if side is BUY or SELL."""
    s = side.upper()
    if s not in ['BUY', 'SELL']:
        logger.error(f"Invalid side: {side}")
        raise ValueError("Side must be 'BUY' or 'SELL'.")
    return s
