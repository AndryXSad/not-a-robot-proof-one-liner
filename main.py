"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The sentence is a concrete, slightly
absurd human habit — burning toast, blaming the toaster, apologizing
to it, then eating the evidence anyway — which no robot could
plausibly claim as its own routine. Python standard library only.
"""

import os

LINE = (
    "I have burned toast, blamed the toaster, apologized to the "
    "toaster, and eaten the toast anyway\u2014try teaching a robot that."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
