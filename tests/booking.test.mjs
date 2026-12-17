import { test } from "node:test";
import assert from "node:assert/strict";
import { classify } from "../docs/booking.js";

// Each row follows the "Records available through" options in the demo.
const recordEnds = [24, 27, 28];
const cases = [
  [24,   ["Positive", "Positive", "Positive"]],
  [27,   ["Unknown",  "Positive", "Positive"]],
  [28,   ["Unknown",  "Negative", "Negative"]],
  [null, ["Unknown",  "Negative", "Negative"]],
];

for (const [booking, outcomes] of cases) {
  for (const [index, end] of recordEnds.entries()) {
    const when = booking === null ? "no booking" : "booked on Nov " + booking;
    test(when + ", records through Nov " + end, () => {
      const [label, reason] = classify(booking, end);
      assert.equal(label, outcomes[index]);
      assert.ok(reason.trim().length > 0);
    });
  }
}

test("a future reservation cannot change what is known on day four", () => {
  assert.deepEqual(classify(27, 24), classify(null, 24));
  assert.deepEqual(classify(28, 24), classify(null, 24));
});
