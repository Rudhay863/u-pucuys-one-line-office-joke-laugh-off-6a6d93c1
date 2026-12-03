"""One-line office joke entry for make.fun's One-Line Office Joke Laugh-Off.

Writes a single original joke about office life to /output/entry.txt.
"""

import os

JOKE = "My manager praised my work-life balance in an email he sent at 11:47 pm."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
