import os

# One number, one reason: $49,850 next Friday.
# Short covering above $48k into thin year-end offers.
# Revised: net-short futures plus thin offers, one exact number.
LINE = 'Bitcoin next Friday: $49,850 — after reclaiming $48k with futures still net short, the next move is short covering into thin year-end offers, not fresh chasing.'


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
