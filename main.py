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
