"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one single-sentence excuse for arriving late (109 characters)
to /output/entry.txt. Runs offline, no network, well under 60 seconds.
"""

import os

TEXT = "Good news: I saved $400 on parking \u2014 bad news: the tow truck took my car, and the impound lot closes at five."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(out_dir + "/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(TEXT)
