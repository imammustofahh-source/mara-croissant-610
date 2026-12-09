"""One line, one whole story: write the entry line to entry.txt."""
import os
from pathlib import Path

# Someone, a change, and reconciliation landing in the last words.
ENTRY = "At 71, Mara sold the bakery she had run for 43 years, then queued at 6:10 every morning for one croissant until the new owner, her estranged son, stopped charging her and wrote 'for Mom, on the house' on the bag."
# Craft notes: the daily queue is the apology neither of them can
# say aloud, so the handwriting on the bag has to say it instead.
# Forty-three years of mornings make one free croissant enormous.
assert len(ENTRY) <= 240, "tiny story over its cap"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
