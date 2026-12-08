#!/usr/bin/env python3
"""Writes the broker-speak listing for Sell the Unsellable to /output/entry.txt.

SPDX-License-Identifier: MIT
"""
import os

LISTING = """$389,000 | 3 Beds | 2 Baths

Welcome home to The Silo House, a striking vertical residence offering generous open-plan living across five characterful levels. Sun-drenched interiors flow effortlessly from one dramatic space to the next, while wraparound glazing frames panoramic views of the valley below.

Key features:
\u2022 A one-of-a-kind cylindrical layout with gently sloping floors throughout
\u2022 Original industrial fixtures and exposed grain-chute detailing
\u2022 A tranquil basement retreat with a soothing ambient hum

This rare opportunity rewards the buyer who appreciates homes with personality, movement, and a roof that keeps the conversation going. Viewing is strictly by appointment, and sensible shoes are advised. Please note the lower level occasionally takes on water during heavy rain, and the roof covering is best described as aspirational.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LISTING)

if __name__ == "__main__":
    main()
