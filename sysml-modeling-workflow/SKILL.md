---
name: sysml-modeling-workflow
description: >-
  Load first for any SysML v2 modeling session in a model-based repo: before editing .sysml files,
  querying or proposing on a SysMLEdge desk, starting a new modeling chat, or when unsure which SysML
  skill to use next. Covers the source-of-truth rule (repo files vs SysMLEdge desk), the session
  preflight, the turn sequence, the SysMLEdge product MCP, optional MemNet working memory, parallel
  workers, and routing to the other sysml-* skills.
metadata:
  pattern: pipeline
  domain: sysml-v2
  version: "2.0"
  pairs_with: [sysml-new-project, sysml-requirements, sysml-traceability, sysml-hardware, sysml-software, sysml-connections, sysml-behaviour-generator, sysml-decomposition, sysml-common-library, sysml-ecad-alignment, sysml-outputs, sysml-refactorer, sysml-part-reviewer]
token_guardrails: |
  - Decide the source of truth from the open repo's README.md before any edit (rule below). Do not guess it from the folder name.
  - Bound desk: query and propose on the SysMLEdge desk; never invent structure from local files. Repo-based or unbound: edit .sysml files first.
  - Read narrowly: Grep for the symbol, then Read about +/-15 lines around it. Do not read a whole deploy-*.sysml every turn.
  - After any .sysml edit, validate with the sysml-v2 MCP if connected, else review the edit with Grep/Read.
  - Route to one specialist sysml-* skill per turn for depth; do not paste sibling skill bodies.
---

# SysML modeling workflow (entry)

Load this skill at the start of SysML modeling work. It decides where the model lives, runs the preflight,
fixes the turn order, and routes to one specialist skill.

## 1. Source of truth (one rule)

The open repo's `README.md` states the model kind: **repo-based** or **SysMLEdge-based**.

| Situation | Working model (SSOT) | How to change it |
|-----------|----------------------|------------------|
| README says SysMLEdge-based, and `rev_status` for this project shows `working_ssot=graph` (bound) | The SysMLEdge desk | `rev_status` / `ask` / `gql` / `pin_map`, then `propose`. A human Saves. Files under `sysml-models/` are the backup after Save. |
| README says repo-based | Files under `sysml-models/` | Edit `sysml-models/models/*.sysml`, validate, then sync outputs and `parts/**`. |
| SysMLEdge-based but unbound, or `rev_status` errors | Files under `sysml-models/` until a human `openProject` sticks | Edit files; do not pretend graph reads succeeded. |
| README has no SSOT line | Unknown | Record the gap and ask the user. |

- **Desk identity:** read `project.toml`. If `[project].desk_id` is set, that is the desk to bind and query; otherwise use `[project].name` as the projectId. Never invent a projectId or desk id.
- Do not skip the desk because the graph lags the files. Do not treat MemNet working memory as a model SSOT.
- If the open repo's `AGENTS.md` names a different model root, follow it. Repo-open checks (submodules, `project.toml`, layout) live in **sysml-new-project** (open-gate mode).

## 2. Session preflight

Before substantive edits, state briefly:

- **project**: model root and short name (from the repo `AGENTS.md` if present)
- **ssot**: repo-based / SysMLEdge-based bound / unbound, per section 1
- **read plan**: which symbols and files; no full deploy read
- **next**: target file (or desk qname) for this turn
- **plan status**: agreed plan, or "skipped" with a one-line reason

Steps:

1. **Project context**: README SSOT kind, model root, `config.yaml`, files to touch. Submodules: edit in the canonical repo.
2. **Plan with the user**: for non-trivial or ambiguous work without an agreed plan, stop and plan first. If the user skips planning, say so in one line.
3. **Cross-file scope**: for rename, impact, or search on a bound desk, query the desk (`gql` / `ask` / `pin_map`). Repo-based or unbound: Grep/Read under the model root, then the sysml-v2 MCP on the file just loaded if connected.
4. **Modeling order**: requirements (nested usages under parents) -> deploy / connections -> behaviour (including commissioning or power-cycle when in scope) -> satisfy / allocate -> outputs and `outputs/diagrams/`. Model first; do not author architecture only in Markdown. If the user names OOSEM, follow an OOSEM method cycle (iterative, not one pass).

## 3. Turn sequence

| Step | Action |
|------|--------|
| 1 | Optional working memory: if a MemNet MCP is connected, probe it (`serve_status`) and pull the campaign map (step 2). If it is down or absent, skip steps 2 and 6. |
| 2 | `pin_map(kind='TSK', locators=['goal=TSK_model_<short>'], depth=2, max_rows=50)` on the catalog session; if the map carries `session=`, read that interior next. |
| 3 | Locate the symbol. Bound desk: product `gql` / `ask`, then `propose`. Repo-based or unbound: Grep, then Read about +/-15 lines at the symbol and edit `models/*.sysml`. |
| 4 | Validate with the sysml-v2 MCP if connected, else review the edit with Grep/Read. Repeat until clean. |
| 5 | If outputs exist and structure changed: **sysml-outputs**. Long requirement `doc`: **sysml-requirements** decomposition gate first. |
| 6 | If MemNet is up: `mutate` the delta (new or changed atoms, refreshed `SYM.line`). |

Skip step 6 for comment- or whitespace-only edits, when MemNet is down, or when the user only asked a question.

Read budget: Grep once per unknown symbol; do not re-grep names already on the map; do not treat an MCP workspace URI index as the model SSOT; do not use Kuzu `sysmledgraph`.

### MemNet construct map (when MemNet is used)

Files (or the bound desk) hold structure and satisfy links. MemNet holds atomised relatives between turns. Use shaped `pin_map` reads and openCypher-shaped `mutate` writes; cue by labels and properties (`goal`, `name`, `qname`, `path`, `requirementId`), not nickname ids.

| SysML v2 | Node label | Typical rels |
|----------|------------|--------------|
| part def/usage | `:PRT` | `:declaredIn`, `:inFile`, `:hasPort` |
| port def/usage | `:POR` | `:typedBy`, port-port `:BIND` |
| connection / link | `:CON` | `:connects`, `:typedBy` |
| requirement | `:REQ` | -- |
| item / flow item | `:ITM` | `:flowOf` |
| state / action / calc | `:BEH` | `:declaredIn` |
| satisfy / allocate | rel only | `:satisfies` / `:allocates` |
| `.sysml` file / locator | `:MOD` / `:SYM` | `:inFile` |

```cypher
MATCH (t:TSK {goal: $goal})
CREATE (p:PRT {name: 'Pdu', kind: 'partUsage'})-[:hasPort]->(por:POR {name: 'pwr_in', kind: 'portUsage', dir: 'in'})
CREATE (p)-[:satisfies]->(:REQ {requirementId: $req})
```

The coordinator handles MemNet cache updates; builders skip this.

## 4. The SysMLEdge MCP

Product MCP `sysmledge` (namespace `user-sysmledge` in Cursor; whatever name your client gives it elsewhere). The URL lives in the MCP config only.

- Allowlist: `rev_status`, `ask`, `gql`, `pin_map`, `propose`. `openProject` and `closeProject` are human-gated.
- Graph write is `propose` only. The agent never finishes Save. `propose` is not Save.
- Every structural read carries `rev.sha` and `rev.stale`. After a human Save, the SysMLEdge MCP must show STALE until reproject.
- Proposals go under `sysml-models/proposals/<id>/` (`PATCH.md` + `delta.sysml`); see [references/day-loop.md](references/day-loop.md) and [assets/proposal-stub.md](assets/proposal-stub.md).
- MemNet is the engine under the desk, not the SysMLEdge MCP. Never use MemNet for product queries.
- Do not use a local tunnel in place of the SysMLEdge MCP. No secrets or tokens in skills or prompts.

Day loop:

```
bound desk:          rev_status / gql / ask -> propose -> human Save -> sync sysml-models/ backup
repo-based/unbound:  edit .sysml -> validate -> outputs / parts -> human Save -> reproject if a desk exists
```

## 5. Parallel workers

When a coordinator runs several workers or sub-agents on one model:

1. Put the SysMLEdge MCP (`sysmledge`) and `projectId@rev` in every worker prompt.
2. Workers use the product allowlist only for model queries and proposals; a MemNet MCP, if present, is for session housekeeping only.
3. Do not run MemNet in-process across workers; use a shared server.
4. After a human Save, the SysMLEdge MCP must show `rev.stale=true` until reproject.

## 6. Routing (one specialist per turn)

| Need | Skill |
|------|-------|
| New project, root/config, load order, opening a SysMLEdgePrj-* repo | **sysml-new-project** |
| Requirements, long `doc` decomposition, stakeholders and use cases | **sysml-requirements** |
| Satisfy / allocate, traceability checks, requirements audit | **sysml-traceability** |
| Hardware parts and physical connector ports | **sysml-hardware** |
| Software parts, logical ports, flow items | **sysml-software** |
| Wiring between parts | **sysml-connections** |
| State machines and actions | **sysml-behaviour-generator** |
| Splitting a large part into nested stages | **sysml-decomposition** |
| Shared `libs/common` changes or file splits | **sysml-common-library** |
| Netlist / ECAD footprints to SysML | **sysml-ecad-alignment** |
| `outputs/` docs and interconnection Mermaid | **sysml-outputs** |
| Rename, migration, blast radius | **sysml-refactorer** (desk: `gql`) |
| Part maturity gate before editing a part | **sysml-part-reviewer** |
| Grammar, OMG release libraries, sysml-v2 MCP setup | **sysml-reference** (only when the user asks) |

If the open repo ships its own skill overlay or skill graph, match it first.

## 7. File rules

- File names: lowercase with hyphens: `requirements-`, `deploy-`, `root-`, optional `connections-` / `behaviour-`.
- Packages: project-specific PascalCase; root package `Project<Name>`.
- Load order: Kernel -> optional ISQ/SI -> libs -> requirements -> optional connections -> deploy -> optional behaviour -> root last in `config.yaml`.
- Common protocol ports use nested pins; physical pin maps stay in `.md`.
- `AGENT-CONTEXT.md` is a thin human stub (catalog session, campaign cue, summary).
- Commissioning, ordered plant setup, sticky DHCP, and power-cycle recovery belong in behaviour and requirements, not only in operator Markdown.

## 8. SysML usage questions

When unsure how to express a construct: search the [SysML Forum](https://groups.google.com/g/sysmlforum) and the [SysML FAQ](https://sysmlforum.com/sysml-faq/) before inventing syntax, and cite the URL used. Do not use them for project architecture already in the model. Stack is textual SysML v2 plus system repos, not commercial modeling GUIs.
