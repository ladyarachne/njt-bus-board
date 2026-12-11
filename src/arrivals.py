import re
from dataclasses import dataclass


@dataclass
class BusArrival:
    route: str
    stop_id: str
    destination: str
    minutes: int


def parse_arrivals(data: dict, stop_id: str) -> list[BusArrival]:
    arrivals = []

    for trip in data.get("DVTrip", []):
        status = trip.get("departurestatus") or ""

        match = re.fullmatch(
            r"in\s+(\d+)\s+mins?",
            status.strip(),
            re.IGNORECASE,
        )

        if not match:
            continue

        arrivals.append(
            BusArrival(
                route=trip["public_route"],
                stop_id=stop_id,
                destination=trip["header"],
                minutes=int(match.group(1)),
            )
        )

    return sorted(arrivals, key=lambda bus: bus.minutes)