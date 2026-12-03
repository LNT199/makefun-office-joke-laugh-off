"""One-line office joke entry.

Writes the joke to the make.fun output file and prints it to stdout.
The entry is a single line, well under the 200-character limit.
"""

import os

ENTRY = "I asked the office AI to summarize my week. It sent my manager a resignation letter."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
