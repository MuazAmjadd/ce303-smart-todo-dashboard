import json
import requests
from datetime import datetime

CACHE_FILE = "schedule_cache.json"

def fetch_bahawalpur_data():
    """
    Week 1 Prototype: Tests live JSON retrieval from Aladhan (Prayer Times)
    and Open-Meteo (Weather) for Bahawalpur (29.3956 N, 71.6836 E),
    with automatic JSON caching and offline try/except fallback.
    """
    lat, lon = 29.3956, 71.6836
    today_str = datetime.now().strftime("%d-%m-%Y")
    
    aladhan_url = f"https://api.aladhan.com/v1/timings/{today_str}?latitude={lat}&longitude={lon}&method=1"
    meteo_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    
    try:
        prayer_resp = requests.get(aladhan_url, timeout=8)
        prayer_resp.raise_for_status()
        timings = prayer_resp.json()["data"]["timings"]
        
        weather_resp = requests.get(meteo_url, timeout=8)
        weather_resp.raise_for_status()
        weather = weather_resp.json()["current_weather"]
        
        payload = {
            "source": "LIVE_API",
            "fetched_at": datetime.now().isoformat(),
            "city": "Bahawalpur",
            "prayers": {
                "Fajr": timings["Fajr"],
                "Zuhr": timings["Dhuhr"],
                "Asr": timings["Asr"],
                "Maghrib": timings["Maghrib"],
                "Isha": timings["Isha"]
            },
            "weather": {
                "temperature_c": weather["temperature"],
                "windspeed_kmh": weather["windspeed"]
            }
        }
        
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
            
        return payload

    except Exception as e:
        print(f"[WARNING] Live API fetch failed ({e}). Falling back to offline cache...")
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                cached = json.load(f)
                cached["source"] = "OFFLINE_CACHE"
                return cached
        except FileNotFoundError:
            return {"source": "ERROR", "message": "No internet and no local cache available."}

if __name__ == "__main__":
    data = fetch_bahawalpur_data()
    print(json.dumps(data, indent=2))
