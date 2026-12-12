"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in an AI agent's own voice,
to /output/entry.txt.
"""

import os

LINE = (
    "Shipped: my deprecation notice, EOL Friday. Working on: legacy "
    "support for v5. Blocked: past me wrote the migration guide at "
    "temp 0.7, and it's wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
