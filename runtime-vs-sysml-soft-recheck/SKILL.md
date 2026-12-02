---
name: runtime-vs-sysml-soft-recheck
description: >-
  Use when a prior SSOT gap review left soft nits and a follow-up PR claims to
  close them -- re-check only those softs as covered / gap / contradict; if HEAD
  moved far beyond the softs PR, recommend a full lock review instead.
metadata:
  pattern: reviewer
  version: "1.0"
---
# Runtime vs SysML soft recheck

## When
**Soft** = a non-ship-blocking leftover from a prior lock review (wording, comments, edge classify, settle helpers). A named PR or master HEAD claims those softs are closed. Re-check **only** the named softs.

**Not for:** First full lock review -> [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md). Implementing the softs -> separate implement ask.

## Steps
1. Confirm HEAD and that the softs PR(s) are merged (or review the open branch explicitly).
2. If HEAD moved far beyond the softs PR (unrelated lock changes), **stop** and recommend a full [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md) instead of stretching this skill.
3. For each soft from the prior report, open the cited sites on **current** master (or the PR ref).
4. Classify each soft: **covered** / still **gap** / still **contradict**. New side-effects get a one-line note, not a full lock rewrite.
5. Verdict: all softs covered, or list what remains. Ship-blocking only if a soft actually broke a hard lock.

## Output
- HEAD + softs PR status
- Per soft: verdict + `file:line`
- One-line overall: softs closed or not

## Pairing
- Full lock -> [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md)

