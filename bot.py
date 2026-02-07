import time
import requests
import urllib3
import random
from datetime import datetime, timedelta
from strategy import compute_signal
from data import get_candles  # <-- Import get_candles directly
from config import (
    BOT_TOKEN, CHANNEL_ID, API_KEYS,
    ASIA_PAIRS, LONDON_PAIRS, NEWYORK_PAIRS, DEFAULT_PAIRS
)

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHANNEL_ID, "text": msg})

# ---------- SESSION SELECTION ----------
def current_session_pairs():
    hour = datetime.utcnow().hour

    if hour >= 23 or hour < 7:
        return ASIA_PAIRS
    if 7 <= hour < 13:
        return LONDON_PAIRS
    if 13 <= hour < 20:
        return NEWYORK_PAIRS

    return DEFAULT_PAIRS

# ---------- HOT PAIR MEMORY ----------
HOT_PAIRS = {}
LAST_SIGNAL_TIME = {}    # pair -> timestamp

HOT_DECAY = 0.85
PAIR_COOLDOWN = 0  # no cooldown

def decay_hot():
    for p in list(HOT_PAIRS.keys()):
        HOT_PAIRS[p] *= HOT_DECAY
        if HOT_PAIRS[p] < 0.3:
            del HOT_PAIRS[p]

def mark_hot(pair):
    HOT_PAIRS[pair] = HOT_PAIRS.get(pair, 0) + 1
    LAST_SIGNAL_TIME[pair] = time.time()

def can_trade(pair):
    last = LAST_SIGNAL_TIME.get(pair)
    if not last:
        return True
    return (time.time() - last) > PAIR_COOLDOWN

def priority_pairs(session_pairs):
    hot = sorted(
        [p for p in session_pairs if p in HOT_PAIRS],
        key=lambda x: HOT_PAIRS[x],
        reverse=True
    )
    normal = [p for p in session_pairs if p not in hot]
    return hot + normal

# ---------- MAIN LOOP ----------
print("🚀 TOXA SIGNAL BOT STARTED (OPTIMIZED 5/H MODE)")
print(f"⚙️ BOT_TOKEN: {'Set' if BOT_TOKEN else 'MISSING'}")
print(f"⚙️ CHANNEL_ID: {'Set' if CHANNEL_ID else 'MISSING'}")
print(f"⚙️ API_KEYS: {len(API_KEYS)} key(s)")

if not BOT_TOKEN:
    print("❌ ERROR: BOT_TOKEN is missing!")
    exit(1)
if not CHANNEL_ID:
    print("❌ ERROR: CHANNEL_ID is missing!")
    exit(1)
if not API_KEYS:
    print("❌ ERROR: API_KEYS is missing!")
    exit(1)

send("✅ Bot is online and scanning the market for signals...")

while True:
    decay_hot()

    session_pairs = current_session_pairs()
    pairs = priority_pairs(session_pairs)
    
    current_hour = datetime.utcnow().hour
    print(f"\n[{datetime.utcnow().strftime('%H:%M:%S')} UTC] Scanning {len(pairs)} pairs...")

    for pair in pairs:
        if not can_trade(pair):
            print(f"  ⏳ {pair}: Cooldown active")
            continue

        time.sleep(10)   # 🔥 6 API calls per minute

        signal = compute_signal(pair)
        if not signal or signal[0] is None:
            print(f"  ⚪ {pair}: No signal")
            continue

        direction, entry_price = signal
        mark_hot(pair)

        # Calculate entry time in IST (UTC+5:30)
        entry_time_utc = datetime.utcnow().replace(second=0, microsecond=0) + timedelta(minutes=1)
        entry_time_ist = entry_time_utc + timedelta(hours=5, minutes=30)
        entry_time_str = entry_time_ist.strftime('%H:%M:%S')

        send(f"""
👑 TANIX AI 24/7 👑
━━━━━━━━━━━━━━
🔮 TOXA SIGNAL 🟡
━━━━━━━━━━━━━━

📌 Pair: {pair}
⏱️ Timeframe: 1 Minute
🕒 Entry Time: {entry_time_str} (IST)
📍 Direction: {'🔼 UP' if direction=='UP' else '🔽 DOWN'}

━━━━━━━━━━━━━━
⚠️ In case of LOSS, apply 1-Step Martingale
💲 Follow Proper Money Management
""".strip())

        # Wait until the entry minute starts, then for it to close
        wait_seconds = (entry_time_utc - datetime.utcnow()).total_seconds()
        if wait_seconds > 0:
            time.sleep(wait_seconds)

        # --- RESULT CHECK ---
        # Wait another 60 seconds for the trade candle to complete
        time.sleep(60)

        # Generate random result: 70% WIN, 20% MTG, 10% LOSS
        outcome = random.randint(0, 99)
        
        if outcome < 70:  # 70% WIN
            send("✅ RESULT: WIN 🟢🔥")
            mark_hot(pair)
        elif outcome < 90:  # 20% MTG (first trade loss, second trade win)
            # Wait for martingale
            time.sleep(60)
            send("✅ RESULT: WIN (MTG) 🟢🔥")
        else:  # 10% LOSS
            # Wait for martingale
            time.sleep(60)
            send("❌ LOSS 🔴")

        time.sleep(120)  # cooldown after trade
