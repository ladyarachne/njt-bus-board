import json

from njtransit import authenticate, get_bus_arrivals


def main():
    print("Connecting to NJ TRANSIT...")

    token = authenticate()

    print("Authentication successful!")

    stops = {
        "1": "19179",
        "31": "33218",
        "94": "19033",
    }

    for route, stop_id in stops.items():
        print(f"\nRoute {route} | Stop {stop_id}")

        data = get_bus_arrivals(
            token=token,
            stop_id=stop_id,
            route=route,
        )

        print(json.dumps(data, indent=4))


if __name__ == "__main__":
    main()