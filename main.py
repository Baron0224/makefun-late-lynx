#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Gate: program writes /output/entry.txt, UTF-8, 1-200 chars.

Judge criteria, in order:
1. A funny excuse for running late today, joke clear alone.
2. Unexpected: not traffic, oversleeping, or a broken alarm.
3. Memorable and quotable, repeated the same day.
4. Vivid and specific: a small scene in a few words.
5. Tight: every word earns its place, lands by the end.

Design (v2, after round 2 scored 1458/6148): v1 staged a
goose blocking the path. That scene is common, "main
character" is a dated meme phrase, and the line never said
how much time the goose actually ate. V2 is built to be
sendable first and funny second (criterion 1): a
neighbor's toddler hid the narrator's left shoe in the
freezer -- a concrete object, a specific hiding place, a
culprit who makes the hiding plausible (4) -- and the
delay is priced in the line itself: ransom negotiations
took eleven minutes. "Ransom negotiations" is the phrase
someone repeats later that day (3), it lands at the very
end (5), and nothing in the scene is traffic, oversleep
or a broken alarm (2).

Alternatives rejected: a man teaching his parrot to say
"excuse me" in a doorway (why not walk around him?);
a kid pressing all 18 elevator buttons (familiar trope,
the v1 weakness in new clothes); 40 wrong coffees making
the narrator an unpaid barista (best phrase lands
mid-line, tail dilutes the ending); the v1 goose.
"""
import os

ENTRY = (
    "My neighbor's toddler hid my left shoe in the freezer, "
    "and ransom negotiations took eleven minutes."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-200 chars, one line).
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
