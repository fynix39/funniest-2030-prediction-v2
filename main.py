#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest 2030 Prediction in One Line".

Writes the one-line prediction to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "In 2030, robots will still make us click every traffic light to "
    "prove we're human — then drive through them perfectly."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
