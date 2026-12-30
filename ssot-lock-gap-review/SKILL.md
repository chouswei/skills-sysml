---
name: ssot-lock-gap-review
description: >-
  Use when reviewing live code against a locked SysML SSOT or named lock bullets,
  or when the owning bot reviews its own PR against the repo's SysML source of
  truth -- classify covered / gap / contradict by system, cite file:line, no
  implement unless asked.
metadata:
  pattern: reviewer
  version: "1.1.2"
---
# SSOT lock gap review

## When
Live codebase vs a **locked model** (SysML parts/ports/items, named lock bullets, or a prior "must match" cut). Output is a review, not a patch.
For a PR you own against the repo's SysML source of truth, use "PR review (the keeper's own PR)" below.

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

## PR review (the keeper's own PR)
1. **When.** You own the repo and the PR. You run this yourself, or your Claude Code run does. No handoff to another bot. Merge per the Merging section of pr-self-review.
2. **Find the SSOT first, in this order:** the repo README "Source of truth" section; the SysML model in the repo; the hosted desk the README names as SSOT. If the repo has no SysML SSOT, say so in one line and stop. Do not invent one.
3. **Read the PR diff** against the default branch, then the touched runtime and the model parts it maps to. Same method as above: every PR change is a claim; classify covered / gap / contradict per system; cite full repo `file:line`; group by system; contradicts first.
4. **Gap and contradict.** A PR change the SSOT does not cover is a gap (claim before build): it must be covered either in this PR or by a model already Saved on the SysMLEdge desk and exported in its own PR (cited by desk rev and requirement ids). A PR change that does the opposite of the SSOT is a contradict.
5. **Do not implement or fix inside the review.** Fixes go back as a follow-up commit or PR, merged per the Merging section of pr-self-review.
6. **Keep projects apart.** Never carry another project's model, findings or private names into this review.
7. **Output.** The Output block below, plus PR `repo#n`, head sha, and the default-branch sha. End with one line: **holding implement** unless the owner asked for the fix.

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
- The owner-facing PR verdict (PASS / NARROW / BLOCK) and the proof bar stay in `pr-self-review` (another repo; no link).

If the SysML task is unclear, start at [sysml-routing](../sysml-routing/SKILL.md).

## History
- 1.1.2 (2026-12-30): the two "the owner merges" lines point to the Merging section of pr-self-review (owner card t607s2902).
- 1.1.1 (2026-12-29): PR review step 4 accepts a behaviour already Saved on the SysMLEdge desk and exported in its own PR (cited by desk rev and requirement ids) instead of requiring the model change in the same PR.
