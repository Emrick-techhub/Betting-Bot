import requests

BASE_URL = "https://live2sport.com/api/v1/matches"
SPORT_SLUGS = {
    "Football": "soccer",
    "Basketball": "basketball",
    "Table Tennis": "table-tennis",
    "Ice Hockey": "hockey",
}

def fetch_matches(sport: str, match_date: str, limit: int = 250):
    params = {"sport": sport, "date": match_date, "limit": min(max(int(limit), 1), 250)}
    response = requests.get(BASE_URL, params=params, timeout=20,
                            headers={"User-Agent": "SportsAnalysisPro/1.0"})
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict):
        raise ValueError("Sports data provider returned an unexpected response.")
    return payload

def normalise_matches(payload):
    matches = payload.get("matches", [])
    if not isinstance(matches, list):
        raise ValueError("The provider response did not contain a valid matches list.")
    output = []
    for m in matches:
        if not isinstance(m, dict):
            continue
        score_obj = m.get("score") or {}
        final_score = score_obj.get("final") if isinstance(score_obj, dict) else None
        live_score = score_obj.get("live") if isinstance(score_obj, dict) else None
        score = live_score or final_score or "—"
        output.append({
            "kickoff": m.get("kickoff_utc") or m.get("kickoff_et") or "Time unavailable",
            "league": m.get("league") or m.get("competition") or "Competition unavailable",
            "home_team": m.get("home_team") or "Home team unavailable",
            "away_team": m.get("away_team") or "Away team unavailable",
            "status": m.get("status") or "unknown",
            "score": score,
            "forecast": m.get("forecast"),
            "market_odds": m.get("market_odds"),
            "raw": m,
        })
    return output
