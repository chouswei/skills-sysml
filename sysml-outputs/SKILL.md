---
name: sysml-outputs
description: >-
  Load when updating outputs/ Markdown (system design report sections, wiki summaries, traceability tables) after model changes, or when drawing an interconnection or wiring Mermaid figure from deploy-*.sysml.
metadata:
  domain: sysml-v2
  version: "2.0.1"
---

# SysML outputs and interconnection figures

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **View and doc sync** | Update `outputs/*.md` from the model |
| **Interconnection Mermaid** | Wiring / interconnection flowcharts from deploy links: follow sysml-interconnection-mermaid |

The model is the source; outputs never introduce nodes or links of their own.

## Mode: View and doc sync

Rules:

- Model is source of truth; do not invent structure only in .md.
- Outputs path: prefer open-repo **AGENTS.md** then house default **`sysml-models/outputs/`**; legacy **`projects/<name>/outputs/`** only when that tree is what the repo uses.
- Normative long prose lives in `.sysml` `doc`. Wiki / `outputs/` / `docs/wiki/` MUST summarise and point at nested requirementIds / part qnames. MUST NOT duplicate parent or child novels.
- Obey sysml-reference references/mcp-rules.md for preview vs visualizeFile.
- For interconnection flowcharts: follow references/interconnection-mermaid.md; prefer short Mermaid; validate with mmdc when user wants rendered assets or CI checks diagrams.
- Submodule / canonical repo: `project-in-another-repo.mdc` (in the open repo), `DOCS_INDEX.md` (in the open repo). MBSE vs implementation: the open repo's `AGENTS.md` scope table when present.
- `outputs/*.md` are for human reading: keep prose short, precise, and non-redundant. Use tables or bullets for dense wiring detail instead of long paragraphs.
- **UTF-8 encoding:** All `.md` files must be saved as UTF-8 (no BOM, no mixed encoding). When syncing from model, preserve UTF-8 throughout. If editing `.md` in an editor, ensure UTF-8 is the output encoding.
- The coordinator handles MemNet cache updates; builders skip this.
- **Special character sanitization:** When merging or exporting `.md` files, replace Unicode special chars with ASCII to prevent Mermaid parser errors:
  - En-dash `–` → hyphen `-`
  - Em-dash `—` → hyphen `-`
  - Right arrow → keep as `->` (ASCII)
  - Double arrow `↔` → `<->`
  - Multiplication `×` → `x`
  - Section symbol `§` → `s.`
- **Mermaid parser safety:** Validate merged `.md` files with `mmdc` before publication; if parse error occurs in a diagram with labels, sanitize Unicode chars in labels first.

**When:** User updated **`.sysml`** and **`outputs/*.md`**, diagrams, or HTML exports should **match** the model.

This skill should help the report read cleanly, not just stay mechanically synced.

**Pairing:** For long-form **`outputs/*.md`** structure, TOC, and section order, see **`project-output-article`** (references `PROJECT_OUTPUT_ARTICLE_STANDARD.md`). For **split** system design packs (**hub + section files**), see **`system-design-report-generator`** — sync **every** section file after deploy edits. The coordinator handles MemNet cache updates; builders skip this.

**Interconnection / IBD-style Mermaid:** See **sysml-interconnection-mermaid** (the `sysml-interconnection-mermaid` skill, if installed; canonical pipeline) and **[references/interconnection-mermaid.md](references/interconnection-mermaid.md)** (layout quick ref). Repo-wide prose rules: `repo-mermaid-rules` (mermaid skill, outside this pack).

### Pipeline

1. **Identify outputs** — Prefer path from open-repo **`AGENTS.md`**, else house default **`sysml-models/outputs/`** (legacy **`projects/<name>/outputs/`** when that is the live tree). Which `.md` (or **`system-design-report/`** hub + `*.md` sections) reference deploy part names, connections, states. For packs, read **hub `llm_toc`** first, then the **section `file`** you need.

2. **Diff narrative** -- Update sections: architecture, part tree, connection summary, behaviour states, **requirements traceability** (`10-requirements-traceability.md` or pack equivalent -- nested requirementIds + satisfy) -- **from** a Grep/Read of deploy, behaviour, and requirements, not from memory. Copy **exact** qualified port paths from deploy for tables (de facto wiring).
   Keep prose terse and factual; avoid repeating port lists in multiple paragraphs when one table or caption suffices.
   **Long model `doc`:** Prefer a short summary plus pointer to **nested requirementIds** (and part qname / `.sysml` path). MUST NOT paste the full parent or child `doc` into wiki or `outputs/`. If a parent requirement `doc` is still a labelled novel (many headings, no short parent + nested children), hand back to **sysml-requirements** (long doc decomposition / v1.5 gate) before expanding Markdown.

3. **Mermaid (system / interconnection)** — For interconnection figures, follow **sysml-interconnection-mermaid** (the `sysml-interconnection-mermaid` skill, if installed) first. Model-first inventory: `architecture-diagrams` (mermaid skill, outside this pack). Placement: Markdown `DiagramPlan` per `mermaid-placement-by-degree` (mermaid skill, outside this pack) **before** fenced blocks. Layout/legend: [interconnection-mermaid.md](references/interconnection-mermaid.md):
   - **Traceability:** part usage names and **exact `link*` edge labels** from deploy (and nested PCBA def for `linkMcuTo*` / `linkPowerTo*`).
   - **Clarity:** prefer one labeled edge per block pair in overview diagrams; collapse repeated channels into a single summary edge when the channel list is already captured in the caption or table.
   - **Mounted controller rule:** if the controller is on a HAT or carrier, show only the physical HAT-to-controller links in the interconnect figure; keep software telemetry links in text or a software-flow diagram.
   - **Layers:** separate **core LAN**, **field uplink**, and **station / edge chains** in distinct subgraphs or vertical bands.
   - **Labels:** short on arrows; expand in a **legend** line or the **Connections** table (SysML `link*` names).
   - **Scope:** split **full deploy** vs **scale-out fabric-only** mini-diagrams instead of one overloaded chart.
   - **`%%` title** line for export/diff identity.
   - **Optional:** `classDef` for office vs field vs terminal; directed `-->` from switch to field legs where it aids reading.
   - **Validate AFTER edit:** Run `mmdc -i <diagram>.mmd` to catch parse errors before rendering or export. **Fix all errors before finalizing.**

3b. **Commissioning / plant-setup diagrams** — When behaviour defines ordered setup or power-cycle recovery, add or refresh a flowchart under **`outputs/diagrams/`** (e.g. **`plant-setup-flow.md`**): steps from the model (sticky reservation → transport → switch visibility → inventory commit); cite parent and nested requirementIds / action names; **no invented architecture** in the diagram alone. Keep site addresses out of **shared** skill templates -- diagrams may mirror the project's modelled examples.
4. **SysML diagrams** — **SysML v2 MCP preview** for structural sanity; **not** **visualizeFile** / **visualize.py** unless user explicitly asks ([mcp-rules](../sysml-reference/references/mcp-rules.md)).

5. **Optional HTML IBD** — If the project defines `ibd_html_path` in `config.yaml`, run `visualize.py --diagram ibd --format html` after deploy edits so **generated** Mermaid matches the model; align **manual** diagrams in `.md` per step 3.

6. **Index** — If new doc area: consider **`docs/DOCS_INDEX.md`** per repo rules (user-directed).

7. **MemNet report atoms** — The coordinator handles MemNet cache updates; builders skip this.

**Workflow ref:** [sysml-modeling-workflow](../sysml-modeling-workflow/SKILL.md) — model first, then outputs

## Done

The touched `outputs/*.md` files match the model, are UTF-8, keep prose short with tables for dense detail, and any Mermaid validates with `mmdc`.

## Mode: Interconnection Mermaid

- Interconnection or wiring figures: follow sysml-interconnection-mermaid (the `sysml-interconnection-mermaid` skill, if installed), with [references/interconnection-mermaid.md](references/interconnection-mermaid.md) as the layout quick ref.

## History
- 2.0.1: method-only pass: the copied Interconnection Mermaid mode replaced by a pointer to sysml-interconnection-mermaid; two self-references repointed there; Done section added (owner card t602s2864).
