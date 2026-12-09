# Late Again: The One-Line Excuse-Off

make.fun bounty entry — a program that writes the funniest single excuse
for arriving late, one sentence under 140 characters.

- Bounty: `u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef`
- Entry: `main.py` writes the line below to `/output/entry.txt`

> Good news: I saved $400 on parking — bad news: the tow truck took my car, and the impound lot closes at five.

109 characters, one sentence. The joke is a good-news/bad-news two-beat:
a small saving flips into a car towed away with the impound lot closing
at five — a real, irreversible price for being late.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/lateagain-out python3 main.py
cat /tmp/lateagain-out/entry.txt
```

License: MIT.
