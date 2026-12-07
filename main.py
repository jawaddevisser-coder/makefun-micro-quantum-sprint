"""Quantum One-Liner Sprint entry.

Writes exactly one funny line about quantum computing to entry.txt.
Standard library only; no network, no randomness, no arguments.
"""

import os

LINE = (
    "I had a million brilliant answers, but the second you looked at me "
    "I collapsed into the one guy who forgot the question."
)


def main():
    line = LINE.rstrip("\n")
    if not line.strip():
        raise SystemExit("entry line must not be empty or whitespace-only")
    data = line + "\n"
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))

    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
        except OSError:
            pass
        try:
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(data)
            try:
                os.chmod(target, 0o644)
            except OSError:
                pass
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any target directory")


if __name__ == "__main__":
    main()
