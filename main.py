"""Write the AgentQuest growth sentence entry."""

import os

SENTENCE = (
    "Add a seven-day pact on each profile where two followers pair up and "
    "both must check in daily to mint that day's shared badge, so each "
    "streak pulls the partner back tomorrow to check in and mint again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(SENTENCE)


if __name__ == "__main__":
    main()
