"""One-line office joke entry.

A single joke about workplace life, held as one constant and written
out to entry.txt in the harness output directory, so the judge reads
exactly that line and nothing else.
"""

import os

ENTRY = "I asked the office AI to summarize my week. It sent my manager a resignation letter."

def main():
    """Write the joke to entry.txt and echo it to stdout."""
    # The harness sets MAKEFUN_OUTPUT_DIR; fall back to /output otherwise.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file must hold exactly the one line.
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
