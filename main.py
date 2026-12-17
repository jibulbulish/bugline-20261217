# SPDX-License-Identifier: MIT
"""Self-incriminating bug line: nine confident wrong passwords."""
# Subject-line shape, reporter obviously at fault, one breath long.
# Total confidence is what convicts this reporter, never the app.
# Nine attempts is not a typo; it is a lifestyle choice.
# The scare quotes around forgot do the accusing all by themselves.
# Any support engineer reading this already knows the root cause.
import os
from pathlib import Path
TEXT = (
    "Bug: app 'forgot' my password after I typed it wrong nine "
    "times with total confidence"
)
def main():
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
