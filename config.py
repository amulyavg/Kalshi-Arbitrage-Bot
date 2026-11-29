import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file

API_KEY_ID = os.getenv("KALSHI_API_KEY_ID")
PRIVATE_KEY_PATH = os.getenv("KALSHI_PRIVATE_KEY_PATH")
ENV = os.getenv("KALSHI_ENV", "demo")

BASE_URL = (
    "https://demo-api.kalshi.co/trade-api/v2"
    if ENV == "demo"
    else "https://api.elections.kalshi.com/trade-api/v2"
)