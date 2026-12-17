# Portfolio design

This is a technical portfolio for internship reviewers. A visitor should be able to try a project, understand my role and inspect the relevant work without opening a university account.

The design is plain, personal and precise. Its starting points are the serif headings and fine rules of my CV, and the soft green of the Family Compass interface. The main visual is a pair of real app screens showing two different decisions. The project index uses an aligned column for the evidence behind each claim.

## Type and spacing

The site uses Georgia for names and titles, with Avenir Next and Segoe UI for the body. Native fallbacks keep the site independent of web fonts. The 16 px base and roughly 1.20 scale give 14, 16, 19, 23, 28 and 33 px roles. Larger titles use responsive sizes. Body copy uses a 1.55 line height and a reading width under 70 characters.

A four-pixel unit guides spacing. Leave more space between projects than between a title and its description. Use thin rules and square edges on the index, a small radius on controls and a larger one on the screenshots. No shadows or decorative animation.

## Color

| Use | OKLCH |
| --- | --- |
| Page | 99% 0.004 145 |
| Ink | 25% 0.033 175 |
| Secondary text | 42% 0.024 175 |
| Rule | 83% 0.022 160 |
| Primary link | 37% 0.068 174 |
| Selected control | 32% 0.057 174 |
| Sample background | 94% 0.022 162 |
| Keyboard focus | 48% 0.15 45 |

## Interaction and checks

Use native controls, underlined text links and visible keyboard focus. The booking example has a text result for every state, and anyone without JavaScript can still read the cases and inspect the Python source. Colors never carry a result on their own. Keep the site static, with no tracking or form submissions. Check the layout in a narrow phone viewport and a desktop browser before publishing.

## Revision history

- December 2026. Added the project index, a worked example and direct evidence links. Kept both original screenshots, a light theme and the single-column layout on phones.

## Review checklist

- Both screens use the original prototype images and descriptive alternative text. The index puts links beside each project on desktop and below it on mobile.
- The booking example has twelve input combinations. Test all of them, including the reset button, when editing the dates.
- Confirm the project links remain keyboard accessible and the status text explains each outcome without depending on color.
