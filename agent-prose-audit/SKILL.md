---
name: agent-prose-audit
description: >-
  Use when asked to audit agent-facing text (AGENTS.md, CLAUDE.md, skills,
  rules, design or spec docs) and replace as much of it as possible with
  checks and models, then prove which remaining text earns its context. Runs
  the no-prose method and adds a MODEL bin: design facts, interfaces,
  requirements and product rules move into a SysML v2 model on a SysMLEdge
  desk, and the ablation gains a model-pointer condition.
metadata:
  pattern: reviewer
  version: "1.0.0"
---
# Agent prose audit (v1.0.0)

## When
Use when the caller asks to audit, prune or justify the agent-facing text of a repo or skill pack. The MODEL bin applies where the described system has, or should have, a SysML v2 model on a SysMLEdge desk.

For sorting claims into delete, enforce or keep, follow the `no-prose` skill (pstack) if installed; this skill does not repeat it. For any desk read or change, follow [sysmledge](../sysmledge/SKILL.md).

If the caller asked for a report only, classify, propose and report; change no file and stage nothing on a desk.

## 1. Inventory and sort
1. Inventory every agent-facing text file in scope with its byte size, as `no-prose` describes.
2. Sort each claim into the `no-prose` bins, plus the MODEL bin below.
3. Report-only runs skip to the Report section. Otherwise apply `no-prose` step 2 first: put the enforceable rules into CI, then shrink the root instructions.

## 2. MODEL bin
A claim goes to MODEL when it states a design fact, interface, requirement, part, port, connection, state machine or product rule of a system that has, or should have, a SysML v2 model.

1. Find the repo's desk and its source-of-truth mode as `sysmledge` describes. No mode declared, or no desk: list the claims as MODEL candidates and ask the owner; do not create a desk unasked.
2. Check the desk for the fact first. Already modelled: delete the prose and leave a pointer. Not modelled: propose it as one staged change on the desk, at the detail level `sysmledge` (How much detail) sets. Staging is not a Save; a Save needs a human's own yes.
3. Replace the prose with one pointer: where the fact lives (desk, package or element) and how to read or change it, pointing to `sysmledge`. Keep no copy of the fact in the text.
4. Never delete prose whose model replacement is not yet Saved and readable. Until then, mark it "MODEL, pending".

## 3. Blinded ablation
Run this only on prose that survives sections 1 and 2, and only when the caller asked for edits or an eval; a report-only run lists it as a next step.

1. Follow the `no-prose` ablation: 1 or 2 real tasks with an objective rubric and probe tests; a prune rule registered before any run (for example, drop the larger text set unless its median beats the smaller one by at least 2 points with no probe regression); 3 fresh isolated replicates per condition on clean commits that differ only in the text under test; a transcript audit of which files were actually opened; blinded diffs and artifacts graded by probe tests and a separate judge.
2. Conditions:
   - A: full current text.
   - B: domain-only text.
   - C: minimal root instructions only.
   - M: the text after the MODEL moves, with model pointers instead of the moved prose, and the desk readable by every run. Add M only when section 2 moved or proposed at least one claim.
3. Compare M with the smallest of A, B and C that passes its probes. M fails the prune rule if its median trails that condition by more than the registered margin, or if any M run fails a probe the other passes or cannot reach the model.

## 4. Report
1. The scorecard per condition: median, replicate spread, probe pass rates, and bytes before and after. For a report-only run: bytes per bin, including MODEL.
2. The MODEL list: each claim, its target desk and element, and whether it is modelled, staged, pending or blocked.
3. Files never opened, leaks or blinding defects, and where extra text helped or hurt.
4. What the prune rule deletes, and each recurring failure to turn into a test, lint or model constraint instead of new prose.

## Done when
- Every in-scope claim sits in exactly one bin, and the per-bin bytes add up to the inventoried bytes.
- Every MODEL claim either has a Saved, readable model element and only a pointer left in the text, or is marked pending or blocked with the reason.
- Each new check or model constraint has been seen to fail on a real violation.
- When the ablation ran: the prune rule was written before the runs, every condition has 3 replicates, and every file that failed the rule is deleted or listed for deletion.
- A report-only run changed no file and staged nothing; `git status` shows the source repos unchanged.
- The Report section is delivered to the caller.

## History
- 1.0.0: first version. Adds the MODEL bin and the model-pointer ablation condition to the `no-prose` method.
