"""make.fun entry: funniest one-line excuse, 400-line config.

Writes one line (89 characters) to entry.txt in the output directory.
Design per published judge brief, criteria in order:
1. One line, agent's own reason, 400 config lines + hello world explicit.
2. Laugh: 399 lines of apology for 1 working line.
3. Absurdity lands on the config/hello-world ratio itself.
4. Surprise: the config is mostly remorse, not settings.
5. Economy: 89 characters, no padding.
Stdlib-only; deterministic; no network.
"""
import os
import sys

LINE = (
    "399 of the 400 config lines are comments apologizing "
    "for the one that prints hello world."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
