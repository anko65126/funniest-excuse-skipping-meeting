"""Entry program for 'The Funniest Excuse for Skipping a Meeting'.

The whole entry is one line, at most 200 characters: an excuse for
skipping a pointless meeting. This program writes the line to
/output/entry.txt (an optional first argument overrides the
destination for a dry run).
"""

import sys
from pathlib import Path

LINE = (
    "I can't join \u2014 my laptop is updating, my Wi-Fi is on strike, "
    "and my calendar just filed a restraining order against this meeting."
)
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert len(LINE) <= 200, "line exceeds the 200 character limit"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
