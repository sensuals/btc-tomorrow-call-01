import os

ENTRY = (
    "BTC squeezes tomorrow to $50,000, 5% over Monday's $47,504 close, as "
    "$342M of shorts stacked at $48,972 and $49,464 cover into negative "
    "funding while short-gamma dealers buy near $50M per 1% under the "
    "$51,216 flip, with Tuesday's ETF print showing FBTC taking in $340M "
    "after Friday's $536M exit. Wrong on a 1h Coinbase close below "
    "$45,894, Monday's low shelf."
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
