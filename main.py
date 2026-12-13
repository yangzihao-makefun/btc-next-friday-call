import os

# Bitcoin entry: one exact number for next Friday, one reason.
# Spot reclaimed 48k while futures stayed net short, so the
# fuel for the next leg is covering, not fresh chasing.
# Revision: one exact number, one concrete reason.
# Thin offers above, crowded shorts below: that is the setup.
# Friday will grade the number; the reason is the trade.
LINE = (
    "Bitcoin next Friday: $49,850 \u2014 after reclaiming $48k with "
    "futures still net short, the next move is short covering "
    "into thin year-end offers, not fresh chasing."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
