import csv, math, os, time
from datetime import datetime
import requests

KALSHI = "https://api.elections.kalshi.com/trade-api/v2/markets/"
US = "https://gateway.polymarket.us/v1/markets/"
SETS = 100
FED = "rdc-usfed-fomc-2027-01-27-"

PAIRS = [
    ("Fed any hike", "KXFED-27JAN-T4.25", [FED + "hike25", FED + "hike50"]),
    ("Fed 50+ hike", "KXFED-27JAN-T4.50", [FED + "hike50"]),
]

def get(url):
    for attempt in range(4):
        time.sleep(3 + attempt * 5)
        r = requests.get(url, timeout=20)
        if r.status_code != 429:
            break
    r.raise_for_status()
    return r.json()

def check_price(value):
    price = float(value)
    if not 0 < price < 1:
        raise ValueError(f"bad price: {price}")
    return price

def log_error(pair, error):
    with open("errors.log", "a") as log:
        log.write(f"{datetime.now().isoformat(timespec='seconds')} | {pair} | {error}\n")

file = "pairs_history.csv"
new_file = not os.path.exists(file)
with open(file, "a", newline="") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["time", "pair", "sets", "cost", "fees", "net"])
    for name, ticker, slugs in PAIRS:
        try:
            k = check_price(get(KALSHI + ticker)["market"]["no_ask_dollars"])
            poly = [check_price(get(US + s + "/bbo")["marketData"]["bestAsk"]["value"]) for s in slugs]
        except Exception as error:
            print(name, "- skipped:", error)
            log_error(name, error)
            continue
        cost = SETS * (k + sum(poly))
        fees = math.ceil(round(7 * SETS * k * (1 - k), 6)) / 100
        fees += sum(round(0.11 * SETS * p * (1 - p), 2) for p in poly)
        net = SETS - cost - fees
        worse = net - 0.01 * SETS * len(poly)   # Polymarket fills 1 cent higher
        print(f"{name}: profit or loss {net:.2f}, if prices slip {worse:.2f}")
        w.writerow([datetime.now().isoformat(timespec="seconds"), name, SETS,
                    round(cost, 2), round(fees, 2), round(net, 2)])