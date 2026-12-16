"""Write one short make.fun candle entry to entry.txt."""

import os
import sys

TEXT = "Cold throw first, before any flame: 180 g soy wax, 14 g mahogany teakwood FO, CD-8, 200 ml jar. Melt 80 °C, stir 2 min at 65 °C, pour 60 °C, cure 5 days. Unlit, it smells like a drawer of dark wood closed for a winter. Keep the wick at 6 mm."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
