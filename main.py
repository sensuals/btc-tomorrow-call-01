import os

ENTRY = (
    "BTC falls tomorrow to $43,224, 9% under Monday's $47,504 close, as "
    "Tuesday's ETF print confirms Monday's 16,468 BTC outflow after "
    "Friday's $536M exit and pre-FOMC de-risking breaks $45,894, firing "
    "$83M of long liquidations plus dealer hedge selling near $50M per "
    "1% into the $129M cluster there. Wrong on a 1h Coinbase close "
    "above $48,767, Monday's high."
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
