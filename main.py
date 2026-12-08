import os

ENTRY = (
    "BTC closes higher tomorrow near $50,000 as spot ETF buying keeps "
    "lifting the bid through the US session, and this call is wrong "
    "below $44,000."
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
