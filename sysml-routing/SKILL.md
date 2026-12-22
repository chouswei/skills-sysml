---
name: sysml-routing
description: >-
  Use first when the SysML task is unclear: scaffold a house tree, operate a
  SysMLEdge desk, hand a model to software, write SysML v2 text from a spec,
  judge configuration readiness, review code against a lock, draw
  interconnection figures, or map a P&ID graph into SysML. Pick one specialist
  after this skill. Diagram format (Mermaid vs D2 vs P&ID) is diagram-routing,
  not this skill.
metadata:
  pattern: pipeline
  version: 1.2.3
---
# SysML routing (v1.2.3)

1.2.3: adds the agent-prose-audit row (audit agent-facing text, with the MODEL bin that moves design facts into a SysML v2 model).

1.2.2 (2026-12-09): the board-tracking row points to the lane's own tracker skill, not to a skill outside this pack.

1.2.0 (2026-12-08) follows SysMLEdge good-model 2.6.0: the traceability row no longer lists `refine` as v2 file syntax.

Pick one path, then open that skill. Do not invent a third host or a second SSOT. Each repo declares its SSOT mode in its repo skills: repo-SSOT (repo SysML canonical, desk a projection) or SysMLEdge (hosted graph is the working truth, repo SysML the backup). No mode declared: ask the owner (sysmledge).

Diagram format (Mermaid vs D2 vs pyDEXPI / SFILES / TikZ) is diagram-routing (the `diagram-routing` skill, if installed), not this skill.

Product skills (SysMLEdge) stay labeled and separate. Shared skills stay generic.

House-tree scaffolding lives in [sysmledge](../sysmledge/SKILL.md) (references/new-project.md). A Cursor-pack skill named `sysml-new-project` (scaffold under `sysml-v2-models/projects/`) is separate.

## Choose

| Signal | Skill | Kind |
|--------|--------|------|
| New house tree under `sysml-models/` | [sysmledge](../sysmledge/SKILL.md) | product (SysMLEdge) |
| SysMLEdge desk day loop, STALE, backup export | [sysmledge](../sysmledge/SKILL.md) | product (SysMLEdge) |
| Bind, stage or Save on a SysMLEdge desk | [sysmledge](../sysmledge/SKILL.md) | product (SysMLEdge) |
| Hand the model to software / UML / traces | [sysml-software-handover](../sysml-software-handover/SKILL.md) | generic |
| Modular family configuration-ready (variation points, variants, configs) | [sysml-v2-configuration-ready](../sysml-v2-configuration-ready/SKILL.md) | generic |
| Write SysML v2 textual notation from a spec (template skeleton, then parse) | [sysml-v2-llm-authoring](../sysml-v2-llm-authoring/SKILL.md) | generic |
| Live code vs a locked model | [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md) | generic |
| Recheck leftover softs after a follow-up PR | [runtime-vs-sysml-soft-recheck](../runtime-vs-sysml-soft-recheck/SKILL.md) | generic |
| IBD / wiring figure in a report | [sysml-interconnection-mermaid](../sysml-interconnection-mermaid/SKILL.md) | house viz (via diagram-routing) |
| P&ID / SFILES / GGILES graph → SysML | sfiles-pydexpi-sysml-bridge (the `sfiles-pydexpi-sysml-bridge` skill, if installed) | generic bridge |
| Track SysML work on a team board | the lane's own tracker skill, named in the repo's AGENTS.md (not part of this pack) | lane |
| Audit agent-facing text (skills, rules, root instructions) and move design facts into a SysML v2 model | [agent-prose-audit](../agent-prose-audit/SKILL.md) | generic |
| Diagram format unclear | diagram-routing (the `diagram-routing` skill, if installed) | generic |
| v2 `satisfy` / `allocate` / nested requirement usage file syntax in a house model (v2 has no `refine` keyword) | Cursor-pack `sysml-traceability` | pack; not in this shared pool |

## Defaults

1. Task unclear → this skill, then one specialist.
2. Desk or `sysml-models/` scaffold → sysmledge.
3. Handover, configuration readiness, writing v2 text from a spec, or code-vs-lock → the matching generic skill.
4. Figures → diagram-routing first when the language is unclear.
