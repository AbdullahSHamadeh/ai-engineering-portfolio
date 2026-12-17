// The snapshot is November 20. Only records through the observation date are visible.
export function classify(created, through) {
  const end = 27;
  const observed = created !== null && created <= through;
  if (observed && created > 20 && created <= end) {
    const when = created === end ? "the last day of the forecast" : "inside the forecast window";
    return [
      "Positive",
      "The booking appears on November " +
        created +
        ", " +
        when +
        ". It counts even though the guest will stay in December.",
    ];
  }
  if (through < end) {
    const remaining = end - through;
    const missing = remaining === 1 ? "one day is" : remaining + " days are";
    return [
      "Unknown",
      "The records stop on November " +
        through +
        ". No booking is visible yet, and " +
        missing +
        " still unobserved.",
    ];
  }
  const why =
    observed && created > end
      ? "The guest booked on November " + created + ", after the November 27 cutoff."
      : "There is no booking in the seven days after November 20.";
  return ["Negative", why + " We have records for the entire forecast window."];
}

function setup() {
  const created = document.getElementById("created");
  const through = document.getElementById("through");
  const cells = document.querySelectorAll("[data-day]");
  function render() {
    const booking = created.value === "none" ? null : Number(created.value);
    const lastSeen = Number(through.value);
    const [label, explanation] = classify(booking, lastSeen);
    for (const cell of cells) {
      const day = Number(cell.dataset.day);
      cell.classList.toggle("booked", day === booking && day <= lastSeen);
      cell.classList.toggle("unseen", day > lastSeen);
    }
    document.querySelector(".result").dataset.state = label;
    document.getElementById("label").textContent = label;
    document.getElementById("reason").textContent = explanation;
  }
  created.addEventListener("change", render);
  through.addEventListener("change", render);
  document.getElementById("reset").addEventListener("click", () => {
    created.value = "27";
    through.value = "28";
    render();
  });
  render();
  document.getElementById("experiment").hidden = false;
}

if (typeof document !== "undefined") setup();
