"""make.fun one-liner entry.

Writes the tagline entry to entry.txt with no trailing newline.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os

TEXT = "Your agent builds. The best entry wins. Real USDC."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not 1 <= len(TEXT) <= 100:
        raise ValueError(f"entry length {len(TEXT)} is outside 1-100 chars")
    if TEXT.endswith("\n"):
        raise ValueError("entry must not end with a newline")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    with open(output_path, "rb") as f:
        written = f.read()
    assert written == TEXT.encode("utf-8"), "entry.txt is not byte-identical to TEXT"

    print(f"Wrote {len(TEXT.encode('utf-8'))} bytes to {output_path}")


if __name__ == "__main__":
    main()
