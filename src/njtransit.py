
import os

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://pcsdata.njtransit.com/api/BUSDV2"

USERNAME = os.getenv("NJT_USERNAME")
PASSWORD = os.getenv("NJT_PASSWORD")


def authenticate() -> str:
    """Authenticate with NJ TRANSIT and return a token."""

    if not USERNAME or not PASSWORD:
        raise RuntimeError(
            "NJT_USERNAME and NJT_PASSWORD must be configured."
        )

    response = requests.post(
        f"{BASE_URL}/authenticateUser",
        files={
            "username": (None, USERNAME),
            "password": (None, PASSWORD),
        },
        timeout=15,
    )

    response.raise_for_status()

    data = response.json()

    if str(data.get("Authenticated")).lower() != "true":
        raise RuntimeError("NJ TRANSIT authentication failed.")

    token = data.get("UserToken")

    if not token:
        raise RuntimeError("NJ TRANSIT did not return a token.")

    return token


def get_bus_arrivals(
    token: str,
    stop_id: str,
    route: str,
    direction: str = "",
) -> dict:
    """Retrieve upcoming buses for a stop and route."""

    response = requests.post(
        f"{BASE_URL}/getBusDV",
        files={
            "token": (None, token),
            "stop": (None, stop_id),
            "direction": (None, direction),
            "route": (None, route),
            "IP": (None, ""),
        },
        timeout=15,
    )

    response.raise_for_status()

    data = response.json()

    if isinstance(data, dict) and data.get("errorMessage"):
        raise RuntimeError(data["errorMessage"])

    return data