import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import logger

# Load API keys from .env
load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

# Create Binance client
client = Client(API_KEY, SECRET_KEY)

# Use Binance Futures Testnet
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

logger.info("Binance client initialized successfully.")