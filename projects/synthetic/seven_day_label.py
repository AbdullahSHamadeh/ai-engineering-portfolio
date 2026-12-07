"""Toy booking labels using synthetic calendar dates only."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Iterable, Literal


@dataclass(frozen=True)
class Reservation:
    created: date
    check_in: date
    check_out: date  # exclusive


Label = Literal["positive", "negative", "unknown"]


def label_night(
    snapshot: date,
    stay_date: date,
    observed_through: date,
    reservations: Iterable[Reservation],
) -> Label:
    """Label an available night using the next 7 complete calendar days."""
    end = snapshot + timedelta(days=7)
    for booking in reservations:
        if (
            snapshot < booking.created <= min(end, observed_through)
            and booking.check_in <= stay_date < booking.check_out
        ):
            return "positive"
    return "negative" if observed_through >= end else "unknown"


def main() -> None:
    snapshot = date(2026, 11, 20)
    stay = date(2026, 12, 15)
    checkout = stay + timedelta(days=1)
    scenarios = {
        "Within the seven-day window": (
            date(2026, 11, 24),
            [Reservation(date(2026, 11, 24), stay, checkout)],
        ),
        "Booked after a complete window": (
            date(2026, 12, 2),
            [Reservation(date(2026, 12, 2), stay, checkout)],
        ),
        "Incomplete history without a booking": (date(2026, 11, 24), []),
    }
    for scenario, (observed, records) in scenarios.items():
        print(f"{scenario}: {label_night(snapshot, stay, observed, records)}")


if __name__ == "__main__":
    main()
