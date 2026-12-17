[Projects](../README.md) · [Software and product work](software.md)

# Family Compass

In a family group chat, a dozen replies can still leave one question unanswered. When is dinner? I used AI coding tools to build two Flutter prototypes that help a family agree on a time. I also wanted to give each person control over what they share.

[Try the browser demo](https://abdullahshamadeh.github.io/SMAC2026/) · [Explore the Flutter code](https://github.com/AbdullahSHamadeh/SMAC2026/tree/main/prototypes/prototype-2)

## Three things to try

Use the guide beside the phone on desktop. On a smaller screen, tap **Demo stories** at the top of the app.

1. **Plan Friday dinner.** In Chat, turn the suggestion into a plan, review the two times, then send the poll. Follow the votes through to a confirmed time and a reminder.
2. **Check Dad’s arrival time.** Ask “Where is Dad?” Compass shows his estimate of 7:20 PM and says who shared it and when.
3. **Try the same question without an update.** Start with no recent information. Compass offers a check-in request instead of guessing his location.

<p>
  <img src="../docs/media/family-compass-planning.png" width="30%" alt="A simulated Friday dinner plan confirmed for 7:30 PM with a reminder">
  <img src="../docs/media/family-compass-sharing.png" width="30%" alt="A sample answer that identifies the person who shared the update and how recent it is">
  <img src="../docs/media/family-compass-private.png" width="30%" alt="No recent update is available, so the app offers to request a check-in">
</p>

The demo uses fictional people and scripted replies, all in the browser. It needs no account, phone number or location access.

## What changed

My first prototype had five tabs. In the second, a dinner suggestion in Chat becomes a draft that the family can review before opening a poll. In December I added a guide so visitors could compare the same question with and without a shared update. The interface supports Arabic navigation and right-to-left layout. Some scripted replies are still in English.

The [15 widget tests](https://github.com/AbdullahSHamadeh/SMAC2026/tree/main/prototypes/prototype-2/test) cover the planning flow, sharing choices, small screens and layout changes. Native-device testing is still open.

[Original prototype comparison](https://github.com/AbdullahSHamadeh/SMAC2026/pull/1) · [Build and test instructions](https://github.com/AbdullahSHamadeh/SMAC2026#readme)
