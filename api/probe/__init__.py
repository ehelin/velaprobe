"""
Vela, log 1 — workflow: NASA APOD daily probe.

Teaches the workflow concept: canned steps triggered on a schedule.
There is no AI in this code. Workflows come first; AI plugs in later.
"""

import json
import os

import azure.functions as func
import requests

NASA_APOD_URL = "https://api.nasa.gov/planetary/apod"


def main(req: func.HttpRequest) -> func.HttpResponse:
    api_key = os.environ.get("NASA_API_KEY", "DEMO_KEY")
    r = requests.get(NASA_APOD_URL, params={"api_key": api_key})
    today = r.json()
    return func.HttpResponse(
        json.dumps({"probed": today.get("title", "unknown"), "date": today.get("date", "")}),
        mimetype="application/json",
        status_code=200,
    )
