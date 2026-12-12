"""Funniest loading screen tip for real life: the parking level."""

import os

ENTRY = "Tip: screenshot the parking level. Future-you will swear it was B2. It was B2. The car is on B4."


def pick_target_path():
    """Prefer a writable /output, otherwise fall back to the cwd."""
    output_dir = "/output"
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        return os.path.join(output_dir, "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    target = pick_target_path()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
