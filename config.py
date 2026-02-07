import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID", "-1003823237985")

API_KEY_1 = os.getenv("API_KEY_1", "599adafdde1e4cbd84bdcce1052437a6")
API_KEY_2 = os.getenv("API_KEY_2", "4650c6d3d678475ead53fa484bf31e12")
API_KEYS = [API_KEY_1, API_KEY_2]
TIMEFRAME = "1min"

ASIA_PAIRS = [
    "USD/JPY",
    "AUD/USD",
    "NZD/USD",
    "AUD/JPY",
    "NZD/JPY",
    "USD/CHF"
]

LONDON_PAIRS = [
    "EUR/USD",
    "GBP/USD",
    "EUR/GBP",
    "EUR/JPY",
    "GBP/JPY",
    "USD/CHF"
]

NEWYORK_PAIRS = [
    "EUR/USD",
    "GBP/USD",
    "USD/CAD",
    "EUR/JPY",
    "GBP/JPY",
    "AUD/USD"
]

DEFAULT_PAIRS = [
    "EUR/USD",
    "USD/JPY",
    "GBP/USD",
    "AUD/USD",
    "USD/CAD",
    "USD/CHF"
]