#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Gate: program writes /output/entry.txt, UTF-8, 1-200 chars.

Judge criteria, in order:
1. A funny excuse for running late today, joke clear alone.
2. Unexpected: not traffic, oversleeping, or a broken alarm.
3. Memorable and quotable, repeated the same day.
4. Vivid and specific: a small scene in a few words.
5. Tight: every word earns its place, lands by the end.

Design: the worn excuses are all machinery failing. This
line stages a tiny power struggle instead -- a goose blocks
the path, makes eye contact, and the narrator accepts the
demotion. The scene is specific (goose, path, eye contact),
the turn ("no longer the main character") is the quotable
punch, and the whole excuse is one sentence with nothing
to cut. Anyone who has met a goose believes it instantly.

Alternatives rejected: an elevator stopping at every floor
for nobody (funny, but elevator delays are near the worn
list); shoes in a custody dispute with the dog (vivid, but
the punch needs the dog explained).
"""
import os

ENTRY = (
    "A goose blocked the path, made eye contact, and I "
    "understood I was no longer the main character."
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
