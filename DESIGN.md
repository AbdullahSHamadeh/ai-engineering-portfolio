# Project notes and booking example

The [personal homepage](https://abdullahshamadeh.github.io/) introduces the work. This repository keeps the technical explanations and the runnable synthetic booking example. The old landing page forwards previous links, including the project and research anchors.

## Interface

The booking example shares the homepage’s midnight background, pale headings and warm links. Its eight calendar cells make the boundary between day seven and day eight visible. The label and explanation convey the outcome even without color. The current reservation disappears when it falls beyond the observation date.

The two selectors and reset button work by keyboard. A live region announces label changes. Narrow screens stack the inputs and preserve the full timeline. Locally served DM Sans, Manrope and IBM Plex Mono include their licenses in [docs/fonts](docs/fonts/).

## Checks

Run the tests listed in the README. The JavaScript suite covers all twelve selector combinations and checks that an unseen reservation cannot affect the label.
