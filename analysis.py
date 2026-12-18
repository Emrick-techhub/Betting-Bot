def analyse_match(sport, match):
    forecast = match.get("forecast") or {}
    odds = match.get("market_odds") or {}
    details = {}
    if forecast.get("predicted_score") is not None:
        details["Provider predicted score"] = str(forecast["predicted_score"])
    if forecast.get("model_pick"):
        details["Provider model pick"] = str(forecast["model_pick"])
    if forecast.get("model_prob_pct") is not None:
        try:
            details["Provider model probability"] = f"{float(forecast['model_prob_pct']):.1f}%"
        except (TypeError, ValueError):
            pass
    if odds:
        for label, key in [("Home odds", "home"), ("Draw odds", "draw"), ("Away odds", "away")]:
            if odds.get(key) is not None:
                details[label] = str(odds[key])
    if details:
        summary = "Provider forecast/odds data is available for this fixture. These are provider-supplied fields, not independently verified predictions."
    else:
        summary = "Fixture found, but no forecast or odds were supplied. No prediction is generated because there is not enough verified statistical data."
    caveat = ("Actual score: " + str(match.get("score", "not available")) +
              ". A forecast is not a guarantee; verify the fixture, competition and market rules.")
    return {"summary": summary, "details": details, "caveat": caveat}
