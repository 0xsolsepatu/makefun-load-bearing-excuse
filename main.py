"""Write the one-line excuse this entry exists to deliver."""

import os

EXCUSE = (
    "My weekend cache was temporary, but it now hides the database "
    "failure we never fixed — clearing it would not reveal the "
    "outage, it would schedule it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
