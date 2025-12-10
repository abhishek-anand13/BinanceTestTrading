import sys
from src.client import get_binance_client
from src.validator import validate_symbol, validate_quantity, validate_side, validate_price
from src.logger import logger

def place_stop_limit_order(symbol, side, quantity, price, stop_price):
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        price = validate_price(price)
        stop_price = validate_price(stop_price)

        client = get_binance_client()
        client.load_markets()
        
        quantity = client.amount_to_precision(symbol, quantity)
        price = client.price_to_precision(symbol, price)
        stop_price = client.price_to_precision(symbol, stop_price)

        
        logger.info(f"Placing Stop-Limit Order: {side} {quantity} {symbol} Price={price} Stop={stop_price}")
        
        # In CCXT/Binance, 'STOP' usually refers to Stop Loss, 'TAKE_PROFIT' to Take Profit.
        # We'll use 'STOP' type which triggers a limit order.
        # Note: 'STOP' usually implies 'STOP_LOSS_LIMIT' or similar depending on exchange.
        # For Binance Futures specifically: 'STOP' or 'TAKE_PROFIT' with 'price' set makes it a Limit order.
        
        params = {
            'stopPrice': stop_price
        }

        order = client.create_order(
            symbol=symbol,
            type='STOP',  # This maps to STOP_LOSS_LIMIT or TAKE_PROFIT_LIMIT usually based on side/price
            side=side.lower(),
            amount=quantity,
            price=price,
            params=params
        )
        
        logger.info(f"Stop-Limit Order Placed: ID {order['id']}")
        print(f"Success: {order}")
        return order

    except Exception as e:
        logger.error(f"Stop-Limit Order Failed: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/stop_limit.py <SYMBOL> <SIDE> <QUANTITY> <PRICE> <STOP_PRICE>")
    else:
        place_stop_limit_order(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
