from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

client = Client(
    os.getenv("API_KEY"),
    os.getenv("API_SECRET")
)

client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

try:
    info = client.futures_account()
    print("✅ Connected")
    print("Available Balance:", info["availableBalance"])
except Exception as e:
    print("❌", e)