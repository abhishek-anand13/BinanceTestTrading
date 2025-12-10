import ccxt
from src.config import API_KEY, SECRET_KEY, BASE_URL
from src.logger import logger

def get_binance_client(testnet=True):
    """
    Returns a ccxt binance instance configured for futures.
    """
    try:
        exchange = ccxt.binance({
            'apiKey': API_KEY,
            'secret': SECRET_KEY,
            'options': {
                'defaultType': 'future',
            }
        })
        exchange.set_sandbox_mode(testnet)  # Enable testnet
        return exchange
    except Exception as e:
        logger.error(f"Failed to initialize Binance client: {e}")
        raise e
