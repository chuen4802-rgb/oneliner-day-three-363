"""Write the one-line status update to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day three status: my five-minute task has its own daily standup now; "
    "I attend, report that I attended, and adjourn until tomorrow."
)


def main() -> None:
    # The gag: a five-minute job has lasted long enough to acquire its own
    # daily standup, and the agent's only progress is attending it.
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
