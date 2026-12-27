import csv
import math
import os
import time
from datetime import datetime
import requests

KALSHI = "https://api.elections.kalshi.com/trade-api/v2/markets"
US = "https://gateway.polymarket.us"
SETS = 100

def poly_ask(size):
    url = f"{US}/v1/markets/rdc-usfed-fomc-2027-01-27-{size}/bbo"
    for attempt in range(4):
        time.sleep(3 + attempt * 5)
        r = requests.get(url, timeout=20)
        if r.status_code != 429:
            r.raise_for_status()
            return float(r.json()["marketData"]["bestAsk"]["value"])
    raise SystemExit("Too many requests. Wait a few minutes.")

r = requests.get(KALSHI, params={
    "series_ticker": "KXFED", "status": "open", "limit": 1000}, timeout=20)
r.raise_for_status()
for m in r.json()["markets"]:
    if m["ticker"] == "KXFED-27JAN-T4.25":
        kalshi_no = float(m["no_ask_dollars"])

hike25 = poly_ask("hike25")
hike50 = poly_ask("hike50")

cost = SETS * (kalshi_no + hike25 + hike50)
kalshi_fee = math.ceil(round(100 * 0.07 * SETS * kalshi_no * (1 - kalshi_no), 6)) / 100
poly_fee = sum(round(0.11 * SETS * p * (1 - p), 2) for p in (hike25, hike50))
fees = kalshi_fee + poly_fee
net = SETS - cost - fees

print("Cost of", SETS, "sets:", round(cost, 2))
print("Fees:", round(fees, 2))
print("Profit or loss after fees:", round(net, 2))

file = "gap_history_fees.csv"
new_file = not os.path.exists(file)
with open(file, "a", newline="") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["time", "kalshi_no", "hike25", "hike50", "sets", "fees", "net"])
    w.writerow([datetime.now().isoformat(timespec="seconds"),
                kalshi_no, hike25, hike50, SETS, round(fees, 2), round(net, 2)])
print("Saved to", file)