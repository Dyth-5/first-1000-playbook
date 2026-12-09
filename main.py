#!/usr/bin/env python3
"""The First $1,000 Playbook (rewritten: one offer, one price, ten clients).

No audience, no ads, no course: sell one boring, useful skill to
people who already have money. One painful problem, solved fast,
ten times — that is the whole playbook.
"""
import os

LINE = 'Sell one boring skill to people who already have money: fix one painful spreadsheet problem for local businesses. Charge $100, deliver in 48 hours, and ask every happy client for two referrals. Ten clients is $1,000. No audience, no ads, no course — one problem, solved fast, ten times.'


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
