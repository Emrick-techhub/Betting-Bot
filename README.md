# Sports Analysis Pro — Automatic Python Edition

## What it does
- Fetches fixtures from a public sports-data endpoint for football, basketball, table tennis and ice hockey.
- Date filters: today, tomorrow, next 3 days, next 7 days.
- Shows fixture status, kickoff, competition, teams and score when supplied.
- Displays provider forecast and market odds only when the provider returns them.
- Caches data for 30 minutes and refreshes the open dashboard every 30 minutes.
- Includes a simple betting-market label converter.

## Data source and important limitation
Uses the public Live2Sport API:
https://live2sport.com/sports-api.php

The provider documents a no-key public endpoint, a rolling date window, personal/research use, gentle request limits and attribution. Coverage and available fields vary by sport/event. The app does not invent missing stats or predictions. See the provider's terms and API page before public/commercial use.

## Run on Windows
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Terminal → New Terminal.
4. Check Python:
   `py --version`
5. Install:
   `py -m pip install -r requirements.txt`
6. Run:
   `py -m streamlit run app.py`
7. Open the local URL shown in the terminal.

If `py` is unavailable, replace `py` with `python`.

## Publish for Android using Streamlit Community Cloud
1. Create/sign into GitHub: https://github.com/
2. Create a new public repository, e.g. `sports-analysis-pro`.
3. Upload all files/folders from this extracted project to the repository root.
4. Open https://share.streamlit.io/
5. Choose **Create app**, select the repository, branch `main`, and main file `app.py`.
6. Deploy. Community Cloud gives you a `*.streamlit.app` URL.
7. Open that URL on Android Chrome → menu ⋮ → Add to Home screen.

The user must perform GitHub sign-in and deployment. The assistant cannot publish to the user's account from this ZIP.

## Refresh behavior
The dashboard refreshes while its browser tab is open. It is not a scheduled server job when the app is closed. The API's own caching and rate limits still apply.

## Safety and accuracy
No bet placement or guarantees. Provider forecasts/odds are shown as provider data and are not independently verified. Verify match identity, kickoff time, competition and market settlement rules before relying on any information.
