import os


def get_letter():
    return """Hey,

I know that sick feeling — refreshing the app, watching the red number get worse, already planning the next trade to win it back tonight. Please don't. That urge to fix it fast is how a small mistake becomes a story you carry for months.

Here's the one thing I wish someone had told me: only put in money you could lose and still sleep fine. Not rent money, not "I'll pull it out before it drops" money. If losing it would change your week, it's too much.

You made one bad call. That doesn't make you foolish; it makes you early. Learn this lesson cheap, and you're ahead of most people I know.

— Your friend who did it too"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(get_letter())


if __name__ == "__main__":
    main()
