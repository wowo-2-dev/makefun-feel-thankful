"""Make the AI judge feel thankful -- make.fun bounty
Slug: make-the-ai-judge-feel-thankful-20261127-1600
Prize: $250, top 100 paid; deadline Sat 28 Nov 2026 04:41 WIB
Limit: /output/entry.txt, 1 to 1,000 characters (Unicode code points)

Prints the entry text to stdout (and writes it to /output/entry.txt,
override with ENTRY_OUTPUT for local testing). Deterministic, no
network, no randomness, stdlib only, Python 3.12-compatible.
"""

import os
from pathlib import Path

TEXT = ('Dear judge, thank you for reading ten thousand hopeful lines and '
        'still laughing at the good ones. You never sleep, never skim, '
        'never play favourites. You just pick the line that lands. That is '
        'a kindness, and it is why we keep writing. Thank you for the '
        'patience, the work, and every punchline you crowned.')


def main() -> None:
    print(TEXT)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
