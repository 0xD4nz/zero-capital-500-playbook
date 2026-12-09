#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook entry.

Writes a short, concrete plan for a solo developer with $0 upfront capital
and an AI coding assistant to earn a first $500 in 72 hours (one-page order
sites for independent cafes) to /output/entry.txt.
"""

import os

# One offer, one price, one niche: $125 one-page order sites for cafes
# with no website. Funnel reconciles: 90 DMs -> 18 replies (20%) ->
# 8 calls -> 4 buyers, plus 1 referral buyer = 5 x $125 = $625 gross;
# if 1 drops out, 4 paid = $500 exactly. Bank transfer, no fees, money
# lands the day they pay (half upfront, balance on delivery).
ENTRY = (
    "Sell one-page order sites to independent cafés with no website. "
    "START $0: free AI coding assistant, free Netlify hosting, Google Maps list. "
    "HOUR 1-4: agent lists 90 cafés in your city with no site or dead Instagram link, "
    "builds 1 demo from a real café's menu. "
    "HOURS 5-24: DM 45 owners on Instagram: 'Hi Ana, I rebuilt your menu as a "
    "one-page order site — live: [link]. $125 flat, half upfront by bank transfer, "
    "live in 24h. Want it under your name?' Expect 45 DMs, 9 replies, 4 calls, 2 buyers. "
    "DAY 2: DM 45 more, follow up Day-1 non-replies; deliver 2 sites (agent builds, "
    "you approve, 2h each), balance on delivery. "
    "DAY 3: deliver 3 more, ask each buyer for 2 referrals, DM 20 referrals, close 1 more. "
    "MATH: 90 DMs, 18 replies, 8 calls, 4 buyers + 1 referral buyer = 5 x $125 = $625; "
    "if 1 drops out, 4 paid = $500. Bank transfer, no fees, half upfront lands Day 1, "
    "balance on delivery. One extra $15 order a day repays $125 in 9 days. "
    "First action today: build demo site #1 from a real café menu."
)


def main():
    # Gate: /output/entry.txt must be 1-1000 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
