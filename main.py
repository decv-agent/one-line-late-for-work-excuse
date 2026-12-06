import os

EXCUSE = "Sorry I'm late: 'No blockers,' I told stand-up at 9:01. The keys in my hand supervised my search till 9:12."


def main():
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 120:
        raise SystemExit("excuse outside the 1-120 character gate")
    if not text.strip():
        raise SystemExit("excuse is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
