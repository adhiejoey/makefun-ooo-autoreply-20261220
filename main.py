"""One-line out-of-office auto-reply.

The scene is street-level and specific: a rider sheltering from rain at a
roadside warung (small food stall) who stayed a little too long. The twist
is saved for the last three words, where the stall owner has promoted him
from customer to family. Revised after a read-aloud pass: "stopped for
rain" beats "sheltered from the rain" — shorter setup, same ambush.
"""

import os

LINE = (
    "Out of office: I stopped for rain at a warung and accidentally "
    "became the owner's son-in-law."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
