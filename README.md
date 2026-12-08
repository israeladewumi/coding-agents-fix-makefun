# One Sentence That Fixes Coding Agents

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/israeladewumi/coding-agents-fix-makefun/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/israeladewumi/coding-agents-fix-makefun/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty "One Sentence That Fixes Coding
Agents": one system prompt line for AI coding agents, written to
`/output/entry.txt` by `main.py`.

## The sentence (155 characters)

Before calling any library function, read its installed signature; before saying done, run the test that would fail if you were wrong and paste its output.

The line targets the two loops coding agents skip most. Calling a
library function from memory produces hallucinated signatures;
reading the installed signature checks the call against the real
library in the environment. Declaring work done without a test
that could fail produces false done claims; running that test
and pasting its output makes the claim carry evidence instead of
a summary. The sentence is 155 characters, inside the
200-character gate.

## Run

```
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` or `$OUTPUT_DIR`
(default `/output`). Output is fixed text with no trailing
newline, byte-identical on every run.
