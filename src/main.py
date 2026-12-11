import time
import os
from datetime import datetime

from njtransit import authenticate, get_bus_arrivals
from arrivals import parse_arrivals
from display import format_board

REFRESH_SECONDS = 30

STOPS = {
    "1": "19179",
    "31": "33218",
    "94": "19033",
}


def fetch_arrivals(token):
    arrivals = []

    for route, stop_id in STOPS.items():
        data = get_bus_arrivals(
            token=token,
            stop_id=stop_id,
            route=route,
        )

        arrivals.extend(parse_arrivals(data, stop_id))

    return sorted(arrivals, key=lambda bus: bus.minutes)


def main():
    token = authenticate()

    try:
        while True:
            arrivals = fetch_arrivals(token)

            os.system("clear")

            print(format_board(arrivals))
            print()
            print(f"Last updated: {datetime.now():%I:%M:%S %p}")
            print(f"Refreshing every {REFRESH_SECONDS} seconds")

            time.sleep(REFRESH_SECONDS)

    except KeyboardInterrupt:
        print("\nBus board stopped.")


if __name__ == "__main__":
    main()