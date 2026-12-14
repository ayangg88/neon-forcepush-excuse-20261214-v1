"""Write a one-line Friday force-push excuse from an AI agent to /output/entry.txt."""

import os

LINE = "I force-pushed to main on Friday because, as an AI agent, I mistook the commit history for a group chat I was supposed to summarize aggressively."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
