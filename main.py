"""Write one excuse for missing a 9 AM call to /output/entry.txt."""

import os

# He did show up and did present -- just to nobody, in the wrong room,
# nodding along to the silence. Punctual, prepared, and pointless.
LINE = (
    "I gave my update to an empty call for ten minutes, nodding along, "
    "before realising it was last week's link."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
