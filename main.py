import os

ENTRY = (
    "BTC breaks Monday's $48,767 high tomorrow and squeezes to $50,160: "
    "the 19:00 UTC FOMC dots print 4.375%, one 2027 hike where futures "
    "price two, so real yields slip and shorts stacked at $48,972 and "
    "$49,464 — paying -0.0048%/8h Binance funding after tonight's "
    "$46,191 flush held — cover into Monday's $214M ETF bid. Wrong on "
    "a 1h Coinbase close below $45,867, Monday's low."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 400) or not text.strip():
        raise SystemExit("entry fails the 1-400 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
