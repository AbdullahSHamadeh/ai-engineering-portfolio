[Back to portfolio](../README.md) · [AI and data projects](ai-and-data.md)

# Seven-day booking forecast: what makes a valid label?

The rental-pricing assignment asked for an estimate of whether a night available today would be reserved within seven days at its offered price, followed by a nightly-rate recommendation. The modeling question is not whether the night eventually sells. It is whether a reservation for that night is created within a defined window.

## Keep two dates separate

- **Stay date:** the night the customer would occupy. It tells us which available night the reservation covers.
- **Reservation creation date:** when the customer booked. It tells us whether the target event happened inside the forecast window.

The prediction inputs end at the availability snapshot. Later reservation records are only for constructing the target, not for constructing the inputs.

## A synthetic example

The snapshot is taken on **November 20** and shows **December 15** available. For this example, the next seven calendar days are **November 21–27 inclusive**. These rows are three independent scenarios, not consecutive events.

| Scenario | When the reservation is created | How much history is known? | Label |
| --- | --- | --- | --- |
| A | November 24, covering December 15 | Booking observed inside the window | **Positive** |
| B | December 2, covering December 15 | History covers all seven days; no earlier booking | **Negative** |
| C | No booking is observed | History stops on November 24 | **Unknown**, not negative |

A useful check is to move the reservation creation date from November 27 to November 28. The stay date stays December 15, but the target changes from positive to negative if the seven-day history is complete. The toy implementation also handles the case where the booking is for a different night.

## Run the illustration

From the repository root:

    python3 projects/synthetic/seven_day_label.py
    python3 -m unittest discover -s projects/synthetic -p 'test_*.py'

This is an independently written illustration of the label definition, not the graded submission. It uses no course data or model weights, and it does not make a price recommendation. In a production workflow, timestamp resolution, the timezone, cancellations and which records were available at the snapshot need explicit definitions.
