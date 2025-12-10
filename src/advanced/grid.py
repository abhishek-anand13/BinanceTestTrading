import sys
from src.client import get_binance_client
from src.validator import validate_symbol, validate_quantity, validate_price
from src.logger import logger

def grid_trading(symbol, quantity, lower_price, upper_price, grid_levels):
    """
    Places a grid of Limit Buy and Limit Sell orders.
    Simple strategy:
    - Calculates grid lines between lower and upper price.
    - Places BUY orders below current price.
    - Places SELL orders above current price.
    """
    try:
        symbol = validate_symbol(symbol)
        quantity_per_grid = validate_quantity(quantity)
        lower = validate_price(lower_price)
        upper = validate_price(upper_price)
        levels = int(grid_levels)
        
        if levels < 2:
            raise ValueError("Grid levels must be >= 2")
        
        client = get_binance_client()
        client.load_markets()
        
        quantity_per_grid = client.amount_to_precision(symbol, quantity_per_grid)
        lower = client.price_to_precision(symbol, lower)
        upper = client.price_to_precision(symbol, upper)

        ticker = client.fetch_ticker(symbol)
        current_price = ticker['last']
        
        logger.info(f"Starting Grid: {symbol} Current={current_price} Range=[{lower}-{upper}] Levels={levels}")
        
        step_size = (upper - lower) / (levels - 1)
        
        orders_placed = 0
        for i in range(levels):
            price_level = lower + (step_size * i)
            # Avoid placing order exactly at current price (market risk) or very close.
            # Logic: If level < current, BUY. If level > current, SELL.
            
            side = None
            if price_level < current_price:
                side = 'buy'
            elif price_level > current_price:
                side = 'sell'
            
            if side:
                logger.info(f"Grid Level {i+1}: Placing {side.upper()} at {price_level:.2f}")
                try:
                    order = client.create_order(
                        symbol=symbol,
                        type='limit',
                        side=side,
                        amount=quantity_per_grid,
                        price=price_level
                    )
                    logger.info(f"Grid Order Placed: {order['id']}")
                    orders_placed += 1
                except Exception as inner_e:
                    logger.error(f"Failed to place grid level {price_level}: {inner_e}")
        
        print(f"Grid Setup Complete. Total Orders: {orders_placed}")

    except Exception as e:
        logger.error(f"Grid Strategy Failed: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/grid.py <SYMBOL> <QTY_PER_GRID> <LOWER_PRICE> <UPPER_PRICE> <LEVELS>")
    else:
        grid_trading(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
