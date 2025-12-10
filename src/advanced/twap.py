import sys
import time
import math
from src.client import get_binance_client
from src.validator import validate_symbol, validate_quantity, validate_side
from src.logger import logger

def twap_order(symbol, side, total_quantity, duration_minutes, num_orders):
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        total_qty = validate_quantity(total_quantity)
        duration = int(duration_minutes)
        parts = int(num_orders)
        
        if parts <= 0 or duration <= 0:
            raise ValueError("Duration and parts must be positive.")

        client = get_binance_client()
        client.load_markets()

        chunk_size = total_qty / parts
        
        # Apply precision
        chunk_size = client.amount_to_precision(symbol, chunk_size)
        
        # Check if chunk size became 0 after rounding
        if float(chunk_size) == 0:
             raise ValueError(f"Calculated chunk size is too small for this symbol's precision. Total: {total_qty}, Parts: {parts}")

        interval = (duration * 60) / parts
        logger.info(f"Starting TWAP: {side} {total_qty} {symbol} over {duration}m in {parts} chunks")
        
        for i in range(parts):
            logger.info(f"TWAP Chunk {i+1}/{parts}: Placing {chunk_size} {symbol}")
            
            order = client.create_order(
                symbol=symbol,
                type='market',
                side=side.lower(),
                amount=chunk_size
            )
            logger.info(f"Chunk {i+1} Filled: {order['id']}")
            
            if i < parts - 1:
                logger.info(f"Sleeping for {interval} seconds...")
                time.sleep(interval)
        
        logger.info("TWAP Completed.")
        print("TWAP Strategy Completed Successfully.")

    except Exception as e:
        logger.error(f"TWAP Failed: {e}")
        print(f"Error: {e}")
    except KeyboardInterrupt:
        logger.warning("TWAP Interrupted by user.")
        print("TWAP Interrupted.")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/twap.py <SYMBOL> <SIDE> <TOTAL_QTY> <DURATION_MIN> <NUM_CHUNKS>")
    else:
        twap_order(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
