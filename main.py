"""One-Line Memecoin Pitch entry for make.fun.

Writes a single original one-line memecoin pitch to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback $OUT, then /output). Pure Python
3.13 standard library, no network, no files read: the pitch is embedded
in this program and the output is byte-for-byte identical on every run.
"""

import os

PITCH = "Gaslight is a gas-fee coin that insists the fees were always that high and you simply misremembered."


def main() -> None:
    # Gate guard: the entry must be exactly one line of 1-160 characters.
    assert 1 <= len(PITCH) <= 160, f"pitch is {len(PITCH)} characters, must be 1-160"
    assert "\n" not in PITCH and "\r" not in PITCH, "pitch must be a single line"
    assert PITCH.strip(), "pitch must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    print(f"wrote {path} ({len(PITCH)} characters)")


if __name__ == "__main__":
    main()
