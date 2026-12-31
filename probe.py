"""
Vela, log 1 — workflow: NASA APOD daily probe.

Teaches the workflow concept: canned steps triggered on a schedule.
There is no AI in this code. Workflows come first; AI plugs in later.

Run:
    pip install -r requirements.txt
    python probe.py
"""

import os
import logging
import requests

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("vela")

NASA_APOD_URL = "https://api.nasa.gov/planetary/apod"
NASA_API_KEY = os.environ.get("NASA_API_KEY", "DEMO_KEY")


def probe():
    r = requests.get(NASA_APOD_URL, params={"api_key": NASA_API_KEY})
    today = r.json()
    log.info(f"probed: {today['title']}")


if __name__ == "__main__":
    probe()
