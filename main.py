"""One-Line Recipe for the Perfect Bowl of Ramen.

Judge criteria, most important first: complete recipe naming broth,
noodles, tare/seasoning, toppings and one memorable trick; cookable
as written with concrete timing; specific surprising trick; single
sentence; no vague slogans. Recipe lane from our playbook: use at
least 90% of the 200-char gate with exact amounts and sequence, and
end on a sensory payoff.
"""

import os

TITLE = "Torched Corn Butter Chicken Ramen"
GATE = 200

CANDIDATES = [
    # Winner: every required element, exact amounts/times, and the
    # torched corn butter trick melting gold as the final image.
    "Simmer chicken backs, kombu, ginger in 1L water 45 min, whisk 2 tbsp miso, sesame, chili oil, add 90g noodles boiled 90 sec, top with jammy egg, scallions, nori, torched corn butter melting gold.",
    # Runner-up: black garlic oil is strong, but no tare amount.
    "Simmer chicken, kombu, ginger 45 min in 1L water, whisk broth with miso, sesame, black garlic oil, add 90g noodles boiled 90 sec, top with jammy egg, scallions, nori and torched corn butter.",
    # Third: pressure-cooked pork is cookable, but chashu adds work
    # the line never explains, so it reads less complete tonight.
    "Pressure-cook pork bones, ginger, garlic 40 min, whisk 400ml broth with miso, sesame, chili oil, add 90g noodles boiled 90 sec, top with chashu, jammy egg, scallions and torched corn butter.",
]

LINE = CANDIDATES[0]


def check(line):
    assert len(set(CANDIDATES)) == 3
    assert all(1 <= len(c) <= GATE for c in CANDIDATES)
    assert "\n" not in line and line.strip() == line
    assert "  " not in line
    assert line.count(".") == 1 and line.endswith(".")
    assert len(line) >= int(GATE * 0.9), "recipe: use at least 90% of gate"
    for needed in ("chicken backs", "noodles", "miso", "jammy egg",
                   "45 min", "90 sec", "torched corn butter"):
        assert needed in line, needed
    assert 25 <= len(TITLE) <= 45


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE}: {LINE}")


if __name__ == "__main__":
    main()
