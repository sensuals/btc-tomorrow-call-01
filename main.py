import os

ENTRY = (
    "BTC breaks Monday's $48,767 high tomorrow and squeezes to $49,650: "
    "Monday's ETF print swung to a $214M net inflow after Friday's $536M "
    "exit, and with the 25bp hike about 95% priced, 2027 dots no more "
    "hawkish than September's 4.125% median leave the shorts stacked at "
    "$48,972 and $49,464 covering into a returning bid. Wrong on a 1h "
    "close below $46,514, Tuesday's low."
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
