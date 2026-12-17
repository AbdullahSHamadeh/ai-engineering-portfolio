# Engineering projects

[Abdullah Hamadeh](https://abdullahshamadeh.github.io/) · [GitHub profile](https://github.com/AbdullahSHamadeh) · [LinkedIn](https://www.linkedin.com/in/abdullah-hamadeh-4b2b3b37a/)

I study AI engineering at MBZUAI in Abu Dhabi. These notes describe the questions I worked on, the code you can run, and my contributions to team projects.

## Interactive examples

| Try it | What you can change | How it works |
| --- | --- | --- |
| [EDA Smart Classroom](https://abdullahshamadeh.github.io/eda.html) | Explore a simulated lesson minute by minute. Try a question privately and see what a teacher might ask next. | [My role, the startup pitch and student privacy](projects/research-and-leadership.md#eda-smart-classroom) |
| [Family Compass](https://abdullahshamadeh.github.io/SMAC2026/) | Start a dinner poll or switch between a shared update and a private one. | [Flutter walkthrough](projects/family-compass.md) |
| [Seven-day booking forecast](https://abdullahshamadeh.github.io/ai-engineering-portfolio/booking.html) | Change a booking date and see when incomplete records leave the training label unknown. | [Python and tests](projects/rental-pricing-case-study.md) |
| [EventFlow](https://abdullahshamadeh.github.io/eventflow.html) | Rearrange machine events without changing how often each one appears. | [Evaluation method](projects/ai-and-data.md#eventflow-temporal-event-prediction) |
| [Receipt Reader](https://abdullahshamadeh.github.io/#receipts) | See why an unreadable total and a zero amount need different outputs. | [Python CLI and tests](https://github.com/AbdullahSHamadeh/A1220-lab1-AbdullahHamadeh) |
| [Abu Dhabi from orbit](https://abdullahshamadeh.github.io/sky.html) | Slide between projected satellite observations and the illustration on my homepage. | [C++ renderer](https://github.com/AbdullahSHamadeh/abdullahshamadeh.github.io/tree/main/art) |

## Team projects

| Project | My role |
| --- | --- |
| [CreditSense](projects/ai-and-data.md#creditsense-loan-risk-assessment) | I presented the features and model choices for our credit risk challenge. My team, The Lions, placed **3rd of 29** on the final in-class Kaggle leaderboard. |
| [Internship discovery platform](projects/software.md#student-co-op-discovery-platform) | As product manager, I coordinated three sprints, designed the student interface and integrated job feeds. |
| [Collaborative document editor](projects/software.md#real-time-collaborative-document-editor) | I worked on sign-in and document loading and built a review panel for AI suggestions. |

## Research and training

- [AI and external auditing](projects/research-and-leadership.md#ai-and-the-future-of-external-auditing) examines an invoice recorded in December for goods delivered in January.
- [Game mechanics and student focus](projects/research-and-leadership.md#gamification) looks at feedback and difficulty in practice quizzes.
- [Khalifa University summer school](projects/research-and-leadership.md#professional-development) covered AI and cybersecurity.

## Run the booking example

Use Python 3.10 or later for the labeling example and Node 22.7 or later for the browser logic tests.

```sh
python3 projects/synthetic/seven_day_label.py
python3 -m unittest discover -s projects/synthetic -p 'test_*.py'
node --test tests/*.mjs
```

I used AI coding tools in some projects. The public examples use synthetic data. I keep course datasets, model weights and private submissions out of this repository.
