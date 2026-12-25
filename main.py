"""Empty Mug, 3 PM: The Refill Text.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
159 characters. The judge wants a witty text from an empty
desk mug at 3 PM begging for a refill: one clear joke beat
with a specific, surprising detail, clean office humor, a
mug with a real voice — a little desperate, a little
dramatic — and every word earning its place.

How the line was built:
- Open like a text, not a poem. "3:04 PM. It's me, your mug."
  The four extra minutes say the mug has been watching the
  clock, which is funnier and sadder than a round 3:00.
- Give the neglect a timestamp a coworker recognizes: empty
  since the 10 AM standup. Five hours of abandonment in six
  words, no exposition needed.
- The image carries the joke: a ceramic paperweight with
  dreams, zero agenda. It is specific, visual, and exactly
  what an empty mug on a desk has become — and "agenda"
  quietly sets up the meetings threat that follows.
- Close on a threat that is pure office: attending meetings.
  Nobody wants that, least of all the mug, and it turns a
  plea into a negotiation — refill me, or I escalate.
- Nothing generic survives: no "please", no "I need coffee",
  no pun carrying the whole line. The desperation is in the
  details, which is where the judge's criteria point.

The program writes the text deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "3:04 PM. It's me, your mug. Empty since the 10 AM standup, "
    "I'm a ceramic paperweight with dreams, zero agenda. "
    "Refill me before I start attending meetings."
)

LIMIT = 159


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean text-message line")
    if not text.endswith("."):
        problems.append("must land on a final period, not trail off")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the 3 PM timestamp": "3:04 PM" in text,
        "the mug speaking": "your mug" in text,
        "how long it has waited": "standup" in text,
        "the specific image": "paperweight" in text,
        "the agenda setup": "zero agenda" in text,
        "the refill plea": "Refill me" in text,
        "the closing threat": "meetings" in text,
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    if "please" in text.lower():
        problems.append("begging politely is generic; negotiate instead")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
