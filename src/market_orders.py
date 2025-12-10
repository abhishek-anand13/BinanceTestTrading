import sys
from src.client import get_binance_client
from src.validator import validate_symbol, validate_quantity, validate_side
from src.logger import logger

def place_market_order(symbol, side, quantity):
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)

        client = get_binance_client()
        client.load_markets()
        
        # Apply precision to quantity
        quantity = client.amount_to_precision(symbol, quantity)

        
        logger.info(f"Placing Market Order: {side} {quantity} {symbol}")
        
        order = client.create_order(
            symbol=symbol,
            type='market',
            side=side.lower(),
            amount=quantity
        )
        
        logger.info(f"Order Placed Successfully: ID {order['id']}")
        print(f"Success: {order}")
        return order

    except Exception as e:
        logger.error(f"Market Order Failed: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python src/market_orders.py <SYMBOL> <SIDE> <QUANTITY>")
    else:
        place_market_order(sys.argv[1], sys.argv[2], sys.argv[3])
