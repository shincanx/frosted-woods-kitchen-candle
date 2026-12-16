import os

ENTRY = """Frosted Woods, Poured in Two Stages
An original candle inspired only by Bath & Body Works Mahogany Teakwood's public notes — not its proprietary formula.
Makes one 200g candle: 182g soy-coconut wax + 18g fragrance (9% load) = 200g. Fragrance split: rich mahogany 7g, black teakwood 6g, dark oak 3g, frosted lavender 2g. Wick: CD 12 cotton wick, 3g, tabbed and centred in a warmed 220ml, 70mm-wide jar.
1) Weigh the three wood oils into one cup and the lavender into a second. Melt the wax in a bain-marie to 75C. 2) Cool to 65C; stir in the mahogany, teakwood and oak for 2 minutes. 3) At 60C add the lavender last, so its frost stays bright over the woods; stir 30 seconds. 4) Pour slowly at 57C, reserving 15g; after 1 hour, remelt the reserve and top up any sinkhole around the wick. 5) Cure lidded for 10 days before lighting.
Safety: trim the wick to 5mm before each burn and never leave the candle unattended or burning over 4 hours.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
