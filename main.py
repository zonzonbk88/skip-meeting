"""make.fun bounty: The Funniest Excuse for Skipping a Meeting.

Gate: /output/entry.txt must be UTF-8 text, 1-200 characters, not only
whitespace. One razor-sharp line excusing the author from a pointless
work meeting or Zoom call.
"""

ENTRY = "Sorry, my calendar just took out a restraining order against this meeting."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
