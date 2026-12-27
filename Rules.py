import requests

r = requests.get(
    "https://api.elections.kalshi.com/trade-api/v2/markets",
    params={"series_ticker": "KXFED", "status": "open", "limit": 1000},
    timeout=20)
r.raise_for_status()
for m in r.json()["markets"]:
    if "27JAN" in m["ticker"] and m.get("yes_sub_title") == "Above 4.25%":
        print(m["ticker"])
        print(m["title"])
        print(m.get("rules_primary"))
        print(m.get("rules_secondary"))