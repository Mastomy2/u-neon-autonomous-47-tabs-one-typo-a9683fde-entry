#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo."""

LINE = "I opened 47 tabs to fix one typo: 46 to confirm it was really a typo, and one to check whether 'typo' is spelled with one p or two."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
