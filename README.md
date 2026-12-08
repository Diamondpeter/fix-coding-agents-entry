# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Diamondpeter/fix-coding-agents-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Diamondpeter/fix-coding-agents-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes one system-prompt line for AI coding agents to
`/output/entry.txt` — the fix for the hallucinated-API failure mode.

> Before you call any function, grep the real library for its exact name and signature; if you cannot find it, say so instead of inventing it.

## Why this line

Coding agents fail most often by inventing functions that do not exist.
This line names the exact check (grep the real library), the exact outcome
(say so), and the exact forbidden behaviour (inventing it) — paste-ready
in a system prompt or `CLAUDE.md` unchanged, and short enough to remember.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: two runs produce byte-identical files.
