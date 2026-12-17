[Portfolio](../README.md) · [Software](software.md) · [Research](research-and-leadership.md)

# Machine learning and data engineering

## CreditSense: Loan Risk Assessment

**Machine learning coursework · The Lions · March and April 2026**

Our team finished **3rd of 29** on the final in-class Kaggle leaderboard. The public leaderboard had shown us in first place before the final evaluation.

We trained on 35,000 synthetic loan applications. The first task was to assign each applicant to one of five ordered risk tiers. The second was to predict an interest rate. Two applicants can fall in the same tier and still receive different rates, so the tier alone cannot answer the second question.

I presented the features we derived from the applications and explained the modeling choices behind the two predictions.

## Short-Term Rental Pricing Assistant

**Individual project · Python, pandas, PyTorch and FastAPI · November and December 2026**

I built an API to estimate the probability that an available night would be booked in the next seven days at a given price. It also compared nearby rates using the price multiplied by the estimated booking probability. I used AI coding tools during development.

For evaluation, I checked the probability estimates against a baseline that always returned the same booking rate. The calibrated model had lower log loss on held-out data. The price suggestions are estimates based on past observations. A change in the model's score alone cannot tell us what a customer would have done at a different price.

[Change the dates in a sample forecast](https://abdullahshamadeh.github.io/ai-engineering-portfolio/booking.html) · [Read the labeling example and run its tests](rental-pricing-case-study.md)

## EventFlow: Temporal Event Prediction

**Deep learning team project · November and December 2026**

We worked on two questions about machines in a factory. What event is likely to happen next? What might a longer sequence of events look like?

I set up the team repository and presented our sequence generation and evaluation work. Our predictor used historical events and sensor readings. Once the simulator sampled a new event, it had no corresponding sensor readings. We trained an event-only Transformer so it could generate the rest of a sequence using the events it had already sampled.

### Why the order matters

[Try all six event orders in the interactive example](https://abdullahshamadeh.github.io/eventflow.html)

Consider two invented sequences. R means recovery and W means warning.

| Sequence | Recoveries | Warnings | Consecutive pairs |
| --- | ---: | ---: | --- |
| R W R W | 2 | 2 | RW, WR, RW |
| R R W W | 2 | 2 | RR, RW, WW |

Both sequences contain the same number of recoveries and warnings. Only the first alternates every time. We therefore compared the frequencies of consecutive pairs and triples in simulated and recorded sequences. We also checked whether samples from the same starting history varied and whether they repeated training sequences exactly.

Among the Transformer, GRU and Markov models, the Transformer came closest to the recorded frequencies of short event patterns. That result leaves open how well it would simulate much longer runs.

## Office Classification Challenge

**In-class Kaggle competition · Team Koshary**

Our team worked on a five-class classification problem, assigning office buildings to quality categories. This was a separate competition from CreditSense.
