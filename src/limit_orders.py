import sys
from src.client import get_binance_client
from src.validator import validate_symbol, validate_quantity, validate_side, validate_price
from src.logger import logger

def place_limit_order(symbol, side, quantity, price):
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        price = validate_price(price)

        client = get_binance_client()
        client.load_markets()
        
        quantity = client.amount_to_precision(symbol, quantity)
        price = client.price_to_precision(symbol, price)

        
        logger.info(f"Placing Limit Order: {side} {quantity} {symbol} at {price}")
        
        order = client.create_order(
            symbol=symbol,
            type='limit',
            side=side.lower(),
            amount=quantity,
            price=price
        )
        
        logger.info(f"Limit Order Placed Successfully: ID {order['id']}")
        print(f"Success: {order}")
        return order

    except Exception as e:
        logger.error(f"Limit Order Failed: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python src/limit_orders.py <SYMBOL> <SIDE> <QUANTITY> <PRICE>")
    else:
        place_limit_order(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
