import requests
import pandas as pd

def load_data(pages: int = 5):
    API_URL = "https://www.balldontlie.io/api/v1/games"
    games = []

    print("📡 Downloading game data...")
    for page in range(1, pages + 1):
        response = requests.get(API_URL, params={"seasons[]": 2024, "page": page})

        # ✅ check if response is OK
        if response.status_code != 200:
            print(f"⚠️ Failed to fetch page {page}. Status:", response.status_code)
            continue

        try:
            data = response.json()
        except Exception:
            print(f"⚠️ Invalid JSON from page {page}. Skipping...")
            continue

        if "data" in data:
            games.extend(data["data"])
        else:
            print(f"⚠️ No 'data' field in page {page} response.")

    if not games:
        print("❌ No games retrieved. Please check your internet or the API status.")
        return pd.DataFrame()

    df = pd.DataFrame(games)
    print(f"✅ Loaded {len(df)} games from API.\n")
    return df
