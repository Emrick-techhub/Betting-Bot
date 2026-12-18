import streamlit as st
import pandas as pd
from datetime import date, timedelta, datetime, timezone
from src.data import fetch_matches, SPORT_SLUGS, normalise_matches
from src.analysis import analyse_match
from src.converter import convert_market, supported_markets, PLATFORMS

st.set_page_config(page_title="Sports Analysis Pro", page_icon="📊", layout="wide")
st.title("📊 Sports Analysis Pro")
st.caption("Automatic multi-sport fixtures and statistical insights • Android-friendly web dashboard")

try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=30 * 60 * 1000, key="auto_refresh_30m")
except Exception:
    st.info("Automatic browser refresh helper is unavailable. Use Refresh now to update.")

with st.sidebar:
    st.header("Controls")
    sport_label = st.selectbox("Sport", list(SPORT_SLUGS))
    window = st.selectbox("Fixture date", ["Today", "Tomorrow", "Next 3 days", "Next 7 days"])
    status_choice = st.selectbox("Match status", ["All", "Upcoming", "Live", "Finished"])
    st.caption("Data source: Live2Sport public API (no API key listed; personal/research use).")
    refresh = st.button("↻ Refresh now", use_container_width=True)
    st.divider()
    st.caption("Refresh interval: 30 minutes. API cache: 30 minutes.")

days = {"Today": 0, "Tomorrow": 1, "Next 3 days": 2, "Next 7 days": 6}
start_date = date.today()
if window == "Tomorrow":
    start_date += timedelta(days=1)
end_date = start_date + timedelta(days=days[window])
if refresh:
    st.cache_data.clear()

@st.cache_data(ttl=1800, show_spinner=False)
def load(sport, start, end):
    all_rows = []
    current = date.fromisoformat(start)
    while current <= date.fromisoformat(end):
        payload = fetch_matches(sport, current.isoformat(), limit=250)
        all_rows.extend(normalise_matches(payload))
        current += timedelta(days=1)
    return all_rows

with st.spinner("Fetching fixtures and refreshing analysis..."):
    try:
        rows = load(SPORT_SLUGS[sport_label], start_date.isoformat(), end_date.isoformat())
        error = None
    except Exception as exc:
        rows, error = [], str(exc)

if error:
    st.error(f"Could not retrieve live data: {error}")
    st.info("Check your internet connection or try again later. The data provider may be temporarily unavailable.")
elif not rows:
    st.warning("No fixtures were returned for this sport and date range. This may mean there are no scheduled events or the provider has no coverage for them.")
else:
    df = pd.DataFrame(rows)
    if status_choice == "Upcoming":
        df = df[df["status"].str.lower().isin(["prematch", "scheduled", "not_started", "upcoming"])]
    elif status_choice == "Live":
        df = df[df["status"].str.lower().isin(["live", "in_progress", "inplay"])]
    elif status_choice == "Finished":
        df = df[df["status"].str.lower().isin(["finished", "completed", "ft"])]
    st.caption(f"Showing {len(df)} fixtures • Last fetched: {datetime.now().astimezone().strftime('%d %b %Y, %H:%M %Z')}")
    display_cols = [c for c in ["kickoff", "league", "home_team", "away_team", "status", "score"] if c in df.columns]
    st.dataframe(df[display_cols], use_container_width=True, hide_index=True)
    st.subheader("Match analysis")
    choices = {f"{r['home_team']} vs {r['away_team']} — {r.get('kickoff','')}": r for r in rows}
    selected = st.selectbox("Select a fixture", list(choices))
    match = choices[selected]
    analysis = analyse_match(sport_label, match)
    st.write(analysis["summary"])
    if analysis.get("details"):
        for key, value in analysis["details"].items():
            st.metric(key, value)
    st.caption(analysis["caveat"])
    st.caption("Data supplied by Live2Sport. This application is independent and is not endorsed by the data provider.")
    st.markdown("[Data: Live2Sport](https://live2sport.com/)")

st.divider()
st.subheader("Betting market name converter")
c1, c2 = st.columns(2)
with c1:
    source = st.selectbox("From platform", PLATFORMS)
with c2:
    target = st.selectbox("To platform", PLATFORMS, index=1)
market = st.selectbox("Market", supported_markets())
if st.button("Convert market"):
    result = convert_market(market, source, target)
    st.write(result if result else "No verified equivalent is listed. Check the platform's exact rules.")

with st.expander("Important data and prediction limitations"):
    st.write("""
    - Fixtures, status and scores are fetched from the provider. Coverage and completeness vary by sport and competition.
    - This version does not independently calculate reliable probabilities from historical team statistics because the public feed's match-level forecast/odds fields may be missing.
    - Where a provider forecast exists, it is displayed separately from actual results; this starter dashboard does not fabricate missing data.
    - No automatic betting, bet placement, guaranteed outcomes, or bookmaker account access.
    - Refreshing every 30 minutes means the dashboard checks for updates on that interval while it is open. It is not a continuously running background service.
    """)
