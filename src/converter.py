PLATFORMS = ["SportyBet", "Football.com", "MSport"]
MAPPING = {
    "Over 2.5 goals": {
        "SportyBet": "Over 2.5 Goals", "Football.com": "Total Goals - Over 2.5", "MSport": "Over 2.5",
    },
    "Under 2.5 goals": {
        "SportyBet": "Under 2.5 Goals", "Football.com": "Total Goals - Under 2.5", "MSport": "Under 2.5",
    },
    "Both Teams To Score - Yes": {
        "SportyBet": "Both Teams To Score - Yes", "Football.com": "Both Teams to Score - Yes", "MSport": "BTTS - Yes",
    },
    "Both Teams To Score - No": {
        "SportyBet": "Both Teams To Score - No", "Football.com": "Both Teams to Score - No", "MSport": "BTTS - No",
    },
}
def supported_markets():
    return list(MAPPING)
def convert_market(market, source, target):
    item = MAPPING.get(market)
    if not item or source not in PLATFORMS or target not in PLATFORMS:
        return None
    return {"source": item[source], "target": item[target],
            "warning": "Illustrative label mapping only. Confirm the exact market and settlement rules on both platforms."}
