"""Christmas Day Bitcoin Call entry.

Writes the forecast text to entry.txt under MAKEFUN_OUTPUT_DIR.
Standard library only; no network, no secrets.
"""

import os

ENTRY = """Bitcoin trades near $47,000 on 7 December after a violent round trip: $61,500 early in the month, a $40,953 weekend low, lowest since January 2024, then a 15% bounce on $46B of daily volume. The trigger: a US security-agency warning that AI advances threaten today's cryptography. Spot ETFs bled $715.6M on 3 December; December outflows total $1.38B after a record $6.2B left in November. The panic looks overdone: no working break of Bitcoin's cryptography has been shown, the 10-session $4.18B outflow streak ended with a $190.2M inflow on 2 December, and sellers look exhausted. Call: $50,000 on Christmas Day, range $44,000-$54,000, 55% confidence. Wrong if ETF outflows top $500M a day again, a credible quantum break is shown, or $43,000 breaks - then a $40,000 retest follows."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
