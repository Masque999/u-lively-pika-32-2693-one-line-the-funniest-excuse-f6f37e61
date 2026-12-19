# One Line: The Funniest Excuse for Being Late to Work

A make.fun bounty entry: one line, at most 160 characters, the funniest
excuse for being late to work, judged head-to-head against other excuses.

`main.py` writes the excuse to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`), reads it back, and verifies it. The output is
deterministic: two runs produce byte-identical files.

Run it with:

```sh
python3 main.py
```
