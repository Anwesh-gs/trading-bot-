import os                                         # To read environment variables
from dotenv import load_dotenv                    # Loads .env file into environment
from binance.client import Client                 # Official Binance API client
from binance.exceptions import BinanceAPIException # Binance-specific error type
from bot.logging_config import setup_logger       # Our custom logger

load_dotenv()                                     # Read .env file and load keys into environment

logger = setup_logger("client")                   # Logger for this file

TESTNET_URL = "https://testnet.binancefuture.com" # Testnet URL (not real money)


def get_client() -> Client:
    # Read API keys from environment variables (loaded from .env)
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    # If either key is missing, stop and show clear error
    if not api_key or not api_secret:
        logger.error("API key or secret not found in .env file")
        raise EnvironmentError("Missing BINANCE_API_KEY or BINANCE_API_SECRET in .env file.")

    try:
        # Create client — testnet=True tells library to use testnet endpoints
        client = Client(api_key, api_secret, testnet=True)

        # Explicitly set futures URL to testnet so orders go to testnet
        client.FUTURES_URL = TESTNET_URL

        logger.info("Binance Futures Testnet client initialized successfully")
        return client

    except BinanceAPIException as e:
        # Log the exact Binance error and re-raise it
        logger.error(f"Failed to connect to Binance: {e}")
        raise