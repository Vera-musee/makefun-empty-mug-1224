"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class MugText:
    """A text from the mug, in three short beats."""

    LIMIT = 160

    def __init__(self):
        self.beats = [
            "hey. it's me, your mug.",
            "empty since 9, watching you drink water like a stranger.",
            "refill me or we both crash at 4.",
        ]

    def render(self):
        line = " ".join(self.beats)
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MugText().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
