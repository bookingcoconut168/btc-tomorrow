#!/usr/bin/env python3
"""BTC Tomorrow entry: writes one fixed, deterministic BTC price call.

Call grounded on live data checked 2026-12-08 ~10:15 +08:
- BTC ~$46,800-$47,800, up ~+1.5% over 24h (CoinGlass: $46,787.8, +1.45%,
  24h range $46,045-$48,750; 24h high $48,766.96 on 2026-12-07).
- BTC crashed 22.6% last week to a $40,833 low on Dec 5 on NSA
  post-quantum advisory fears, then rebounded ~17% off the low.
- Catalyst: FOMC rate decision Wed Dec 9, 2:00 PM ET - a 25bp hike to
  4.00%-4.25% is ~95% priced in (CME FedWatch), so the decision clears
  the uncertainty capping risk assets.
"""

import os

CALL = (
    "Tomorrow BTC extends its rebound from the $40,833 quantum-crash low, "
    "climbing through $48,750 toward $50,000 as the Fed's Dec 9 decision \u2014 "
    "a 25bp hike to 4.00\u20134.25% already ~95% priced in \u2014 lifts the "
    "overhang that has capped risk assets since the quantum scare. "
    "The call is dead on a daily close below $45,850."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
