[Portfolio](../README.md) · [Machine learning projects](ai-and-data.md)

# When does a booking count?

On November 20, a room is available for the night of December 15. A guest reserves it on November 28. The room sells, but the seven-day forecast window ended on November 27. For this forecast the label is **negative**.

[Change the dates in the interactive example](https://abdullahshamadeh.github.io/ai-engineering-portfolio/booking.html) · [Python implementation](synthetic/seven_day_label.py) · [Tests](synthetic/test_seven_day_label.py)

## Defining the training target

In my data engineering project, I built a pricing assistant that compared possible nightly rates using predicted booking probabilities. The example here isolates the labeling step and uses invented records.

- The **snapshot date** sets the start of the forecast. Only information already available at the snapshot goes into the model.
- The **stay date** is the night a guest would occupy. A reservation must cover that night. Checkout is exclusive.
- The **creation date** is when the guest booked. The next seven calendar days after the snapshot count, including day seven.

## Three records for the same night

Each row below is a separate example. The snapshot is November 20 and the stay date is December 15.

| Reservation created | Records available through | Label | Why |
| --- | --- | --- | --- |
| November 24 | November 24 | Positive | The booking is already visible inside the window. |
| November 28 | November 28 | Negative | The whole window passed before the guest booked. |
| No booking observed | November 24 | Unknown | Three days of the window are still unobserved. |

Treating the third row as negative would teach the model that a missing outcome means no booking. The coursework pipeline excluded incomplete forecast windows. The small example below also shows when an early positive can already be identified.

## Run the example locally

Use Python 3.10 or later in the repository root. The example only needs the standard library.

```sh
python3 projects/synthetic/seven_day_label.py
python3 -m unittest discover -s projects/synthetic -p 'test_*.py'
```

The script prints positive, negative and unknown. It uses no private rental records or trained model weights.

To check all twelve combinations in the [interactive example](../docs/booking.js), run the [browser logic tests](../tests/booking.test.mjs) with Node.js (tested on v25.8.2).

```sh
node --test tests/booking.test.mjs
```
