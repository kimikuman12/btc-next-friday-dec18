# BTC next-Friday call: one exact number, one dated reason.
# Dec 18, 2026 is the third Friday: monthly options expiry and
# quadruple witching. Dealer hedging around the max-pain strike
# buys dips and sells rips, so the pin, not momentum, sets the print.
import os

LINE = (
    "BTC $47,850 Fri Dec 18: quadruple-witching expiry pins price "
    "to max pain; dealer hedging buys dips, sells rips - range wins."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open(os.path.join("out", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(len(LINE), "chars,", len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
