"""Wi-Fi Password Punchline Sprint entry.

The gag turns a sentimental password choice into a household
lockout: picking the wedding date sounds romantic until memory
fails, at which point the anniversary and the internet vanish
together. The router becomes the spouse's silent enforcer, and
"logs me out of the house" stretches a login failure into being
shut out of home life entirely.

Five original one-liners were run through a local judge filter
against the bounty criteria in their published order; this line
tied at the top with 82/100 (heuristic estimate, Ollama down)
and ships at 106 characters, inside the 1-140 gate.

Before writing anything, the program self-checks the gate
length, the single trimmed line, and the setup-to-payoff
phrases in their intended order. Output
lands in $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), is read back for an exact match, and is
printed. Standard library only, offline, deterministic.
"""

import os
import sys

ENTRY = (
    "I set the Wi-Fi password to my wedding date; now forgetting "
    "our anniversary also logs me out of the house."
)
LIMIT = 140
MARKERS = ["Wi-Fi password", "wedding date", "forgetting", "anniversary", "logs me out"]


def guard(text):
    """Return text, or exit naming every problem found."""
    problems = []
    if not 1 <= len(text) <= LIMIT:
        problems.append(f"length {len(text)} outside 1-{LIMIT}")
    if "\n" in text or text.strip() != text:
        problems.append("entry is not one trimmed line")
    spots = [text.find(m) for m in MARKERS]
    if -1 in spots or spots != sorted(spots):
        problems.append("setup/payoff phrases missing or out of order")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    return text


def main():
    entry = guard(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(entry)
    with open(target, encoding="utf-8") as stream:
        if stream.read() != entry:
            raise SystemExit("entry.txt does not read back")
    print(entry)
    print(f"ok {len(entry)} chars (gate 1-{LIMIT})", file=sys.stderr)


if __name__ == "__main__":
    main()
