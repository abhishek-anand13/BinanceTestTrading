import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")
BASE_URL = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")  # Default to Testnet

if not API_KEY or not SECRET_KEY:
    print("WARNING: API_KEY or SECRET_KEY not found in .env file.")
