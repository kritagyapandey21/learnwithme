import requests
import time
from config import API_KEYS, TIMEFRAME

_api_key_index = 0

def get_next_api_key():
    global _api_key_index
    if not API_KEYS:
        return None
    key = API_KEYS[_api_key_index % len(API_KEYS)]
    _api_key_index += 1
    return key

def get_candles(pair, retries=3):
    api_key = get_next_api_key()
    if not api_key:
        print("❌ No API keys configured.")
        return []
    url = (
        f"https://api.twelvedata.com/time_series"
        f"?symbol={pair}&interval={TIMEFRAME}"
        f"&apikey={api_key}&outputsize=30"   # ✅ FIXED: Increased to 30
    )

    headers = {
        "Accept-Encoding": "gzip, deflate"
    }

    for attempt in range(retries):
        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=10,
                verify=False
            )

            if response.status_code != 200:
                time.sleep(2)
                continue

            data = response.json()
            return data.get("values", [])

        except Exception as e:
            if attempt == retries - 1:
                print(f"⚠️ Data fetch failed for {pair}: {e}")
                return []
            time.sleep(2)
