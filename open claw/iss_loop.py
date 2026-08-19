"""
ISS Watch Loop — a free, local version of the course's "in-session loop" project.

What it does (same concept as the Claude Code /loop project):
  - HEARTBEAT: a timer that fires every N seconds (this is the "in-session loop" idea)
  - BEAT: each fire fetches the ISS's real live position and prints it
  - It runs only while this script is open — close it (Ctrl+C) and the loop dies.
    That's the whole lesson of an in-session loop: nothing survives you walking away.

No API key, no billing, no Claude Code needed — just Python + the internet.
Data source: the free Open Notify API (http://open-notify.org/Open-Notify-API/ISS-Location-Now/)
"""

import time
import urllib.request
import json
from datetime import datetime, timezone

ISS_API_URL = "http://api.open-notify.org/iss-now.json"
INTERVAL_SECONDS = 60  # "every minute" — same as the course's /loop example


def get_iss_location():
    """Fetch the ISS's current latitude/longitude. One 'beat' of the loop."""
    with urllib.request.urlopen(ISS_API_URL, timeout=10) as response:
        data = json.loads(response.read().decode())
    lat = float(data["iss_position"]["latitude"])
    lon = float(data["iss_position"]["longitude"])
    timestamp = datetime.fromtimestamp(data["timestamp"], tz=timezone.utc)
    return lat, lon, timestamp


def run_loop():
    print("Watching the ISS. Press Ctrl+C to stop (this IS the loop dying — that's the point).")
    print(f"Heartbeat: every {INTERVAL_SECONDS} seconds\n")

    beat_number = 0
    try:
        while True:  # <-- the heartbeat: this is what "in-session loop" means
            beat_number += 1
            try:
                lat, lon, ts = get_iss_location()
                print(
                    f"[Beat {beat_number}] {ts.strftime('%Y-%m-%d %H:%M:%S UTC')} "
                    f"— ISS is at lat={lat:.4f}, lon={lon:.4f} "
                    f"(map it: https://www.google.com/maps?q={lat},{lon})"
                )
            except Exception as e:
                print(f"[Beat {beat_number}] Could not fetch ISS location: {e}")

            time.sleep(INTERVAL_SECONDS)  # wait for the next beat
    except KeyboardInterrupt:
        print("\nLoop stopped. Notice: nothing is running anymore. That's an in-session loop.")


if __name__ == "__main__":
    run_loop()