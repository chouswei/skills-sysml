---
name: ssot-lock-gap-review
description: >-
  Use when reviewing live code against a locked SysML SSOT or named lock bullets
  -- classify covered / gap / contradict by system, cite file:line, no implement
  unless asked.
metadata:
  pattern: reviewer
  version: "1.0.1"
---
# SSOT lock gap review

## When
Live codebase vs a **locked model** (SysML parts/ports/items, named lock bullets, or a prior "must match" cut). Output is a review, not a patch.

**Not for:** Ordinary smell/PR process alone -> pack `code-reviewer` / `pr-reviewer`. Part-maturity gates -> `sysml-part-reviewer`. Requirements matrix alone -> `sysml-requirements-audit`.

## Method (binding)
1. **Parts, ports, items first.** Every part is a system. Parent orchestrates ports only.
2. **Confirm HEAD** (sha, time in the user's zone) and which PRs landed for this lock.
3. **Read the lock, then the runtime** -- never invent paths or line numbers. Missing = **gap (not found)**, not contradict.
4. Per claim, one of:
   - **covered** -- code matches the lock
   - **gap** -- missing vs the lock (or SysML-only with no runtime object)
   - **contradict** -- code does the opposite or a different shape
5. **Group by system** (the parts under review). Highest-severity contradicts first inside each system.
6. Cite **full repo `file:line`**. Separate **on master** vs **open PR branch** vs **SysML-only** when they differ.
7. **Do not implement** unless the asker explicitly asks.
8. When a **release gate** is asked, label each contradict **ship-blocking** or **soft**.

## Cross-check habits
- Session / handle IDs: who mints them, who may see them, what must stay off the wire.
- Writer / apply paths: destinations named by the lock.
- Multi-step protocols the lock splits (publish vs acknowledge vs apply): each step lands where the lock says.
- Clients the lock forbids (a caller entering a service or nest it must not call).
- Extras / polls / housekeep that act as a **second channel** beside the locked port.
- Tests that still assert the old contradict.

## Output
- HEAD + PR status (merged / open; runtime vs SysML-only)
- Per system: covered / gap / contradict with `file:line`
- Short **verdict** (distance from lock; ship-blocking or soft only when asked)
- One line: **holding implement** unless asked to cut

## Pairing
- Deep code smell -> pack `code-reviewer`
- PR process -> pack `pr-reviewer`
- SysML req coverage -> `sysml-requirements-audit`
- After softs land in a follow-up PR -> [runtime-vs-sysml-soft-recheck](../runtime-vs-sysml-soft-recheck/SKILL.md)
- How the model was handed to software -> [sysml-software-handover](../sysml-software-handover/SKILL.md)

If the SysML task is unclear, start at [sysml-routing](../sysml-routing/SKILL.md).

