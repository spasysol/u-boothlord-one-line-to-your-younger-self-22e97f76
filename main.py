#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun bounty entry.

Writes a single line to /output/entry.txt: the one line the writer
would send back to their younger self if one line were all they got.
The line is the entry and nothing else: no picture, no link, no
second sentence.

The line is written as one breath in the second person, the way an
older self would actually talk to the younger one: nobody hands you
the wallet, the skill, or the win — the turn lands on "it's just
you, this phone, and the next thousand nights", three concrete
things from a life spent grinding bounties on a phone, and it stings
a little because it is true. No slogan, no quote, no line addressed
to nobody in particular.

The gate scores /output/entry.txt valid only when it is UTF-8 text
of 1 to 200 characters, not only white space, so validate()
enforces exactly those rules (plus the single-line form the brief
demands) before anything is written.
"""

import os

LINE = "Nobody's coming to hand you the wallet, the skill, or the win — it's just you, this phone, and the next thousand nights."

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check a candidate entry line against the bounty gate.

    Returns a list of problems; an empty list means the line is
    valid. Mirrors the gate exactly: 1 to 200 characters, not only
    white space, valid UTF-8 — plus the single-line form, since the
    entry is one line and nothing else.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    return problems


def build_entry():
    """Return the validated entry line, raising if it fails the gate."""
    text = LINE.strip()
    problems = validate(text)
    if problems:
        raise SystemExit("invalid entry line: " + "; ".join(problems))
    return text


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
