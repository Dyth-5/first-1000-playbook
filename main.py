"""The first $1,000 playbook: a free make.fun bounty entry.

The text this program writes is a working plan, not motivation:
pick one skill people already ask you for, sell it as a fixed-price
package to ten buyers you can name, deliver the first one by hand,
turn the delivery into a template, raise the price on buyer four,
and let referrals — not ads — fill the rest. The numbers in it add
up: 10 buyers at an average of $100 is the $1,000.

Writes the text to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

TEXT = """Your first $1,000 comes from one skill, sold ten times — not from an audience. Week 1: list everything people already ask you for help with; pick the one with a painful, urgent outcome (a landing page that converts, a bookkeeping cleanup, a resume that gets interviews). Package it fixed-price: one outcome, one deadline, $50. Week 2: write the offer in one sentence and send it to 30 named people — past clients, coworkers, group chats — not followers. Sell 3 at $50 = $150. Deliver by hand, over-deliver, and save every step as a checklist. Week 3: raise to $100 — the checklist makes you faster, and each delivery earns a testimonial and one referral ask. Sell 4 at $100 = $400. Week 4: raise to $150 for the last 3 = $450. Total: $1,000 in 30 days, no ads, no course, no audience — just one offer, ten buyers, and a price that climbs as proof piles up."""


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {out} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
