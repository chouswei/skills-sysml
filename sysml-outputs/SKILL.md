---
name: sysml-outputs
description: >-
  Load when updating outputs/ Markdown (system design report sections, wiki summaries, traceability tables) after model changes, or when drawing an interconnection or wiring Mermaid figure from deploy-*.sysml.
metadata:
  domain: sysml-v2
  version: "2.0"
---

# SysML outputs and interconnection figures

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **View and doc sync** | Update `outputs/*.md` from the model |
| **Interconnection Mermaid** | Wiring / interconnection flowcharts from deploy links |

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

**Interconnection / IBD-style Mermaid:** See **[sysml-outputs](../sysml-outputs/SKILL.md)** (canonical pipeline) and **[references/interconnection-mermaid.md](references/interconnection-mermaid.md)** (layout quick ref). Repo-wide prose rules: `repo-mermaid-rules` (mermaid skill, outside this pack).

### Pipeline

1. **Identify outputs** — Prefer path from open-repo **`AGENTS.md`**, else house default **`sysml-models/outputs/`** (legacy **`projects/<name>/outputs/`** when that is the live tree). Which `.md` (or **`system-design-report/`** hub + `*.md` sections) reference deploy part names, connections, states. For packs, read **hub `llm_toc`** first, then the **section `file`** you need.

2. **Diff narrative** -- Update sections: architecture, part tree, connection summary, behaviour states, **requirements traceability** (`10-requirements-traceability.md` or pack equivalent -- nested requirementIds + satisfy) -- **from** a Grep/Read of deploy, behaviour, and requirements, not from memory. Copy **exact** qualified port paths from deploy for tables (de facto wiring).
   Keep prose terse and factual; avoid repeating port lists in multiple paragraphs when one table or caption suffices.
   **Long model `doc`:** Prefer a short summary plus pointer to **nested requirementIds** (and part qname / `.sysml` path). MUST NOT paste the full parent or child `doc` into wiki or `outputs/`. If a parent requirement `doc` is still a labelled novel (many headings, no short parent + nested children), hand back to **sysml-requirements** (long doc decomposition / v1.5 gate) before expanding Markdown.

3. **Mermaid (system / interconnection)** — Load **[sysml-outputs](../sysml-outputs/SKILL.md)** first. Model-first inventory: `architecture-diagrams` (mermaid skill, outside this pack). Placement: Markdown `DiagramPlan` per `mermaid-placement-by-degree` (mermaid skill, outside this pack) **before** fenced blocks. Layout/legend: [interconnection-mermaid.md](references/interconnection-mermaid.md):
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

## Mode: Interconnection Mermaid

**Audience:** LLM editing **`outputs/**/*.md`** interconnection / wiring **flowcharts** from **`deploy-*.sysml`**.

**Source of truth:** model (`part`, `connection link*`, nested PCBA `link*`) — never invent nodes or links in `.md` alone.

---

### When to use

| User intent | This skill |
|-------------|------------|
| Interconnection view, wiring diagram, IBD-style deploy figure | **Yes** — primary |
| Behaviour sequence / state machine | **No** — `mermaid` behaviour refs |
| SysML MCP preview / validate only | **No** — [sysml-reference](../sysml-reference/SKILL.md) |
| Full report section prose + tables | Pair [sysml-outputs](../sysml-outputs/SKILL.md) |

---

### Skill stack (load order)

1. **`sysml-modeling-workflow`** — if `.sysml` also changes this turn
2. **MemNet** — The coordinator handles MemNet cache updates; builders skip this.
3. **This skill** — interconnection pipeline below
4. **`mmdc`** — validate fenced blocks in section `.md` before done

Placement plan: Markdown `DiagramPlan` tables per `mermaid-placement-by-degree` (mermaid skill, outside this pack).

---

### Pipeline (mandatory)

```text
1. Inventory   config.yaml deployment_part → rg "connection link" in deploy-*.sysml
2. Classify    typedBy / intent bucket per link (L2, power, control, field) — p0:types
3. Split       one intent family per figure (≤6 nodes, hub degree ≤6) — split gate
4. Scope       DiagramPlan <figureId> — figure_includes / figure_uses — p1:scope
5. Place       anchor, ranks, mates, lanes, rank_span audit — p2 / p2b / p2c
6. Edge order  spokes → chains → chords → uplinks — p3:edges
7. Materialise patch section .md (%% figure-id); legend + Connections table — p4
8. Validate    mmdc -i <section>.md — p5:review (max 2 layout iterations on graph only)
```

**Rule:** Steps 1–6 touch the **placement plan only** (Markdown tables in-prompt). Do **not** hand-edit fenced ` ```mermaid ` until pre-materialise gate passes.

On layout failure: rewind **p2/p3** on graph — never patch crossings in `.md`.

---

### Figure rules

Node, edge, label, layer, hub, chain, uplink and title rules: [references/figure-rules.md](references/figure-rules.md).

---

### Section file pattern

Typical path: `outputs/system-design-report/04-interconnection.md`.

Each figure: heading → fenced `mermaid` with `%% <figureId>` first line → one-line legend mapping short tokens to `link*`.

**Worked example:** a project `04-interconnection.md` section (figure id such as `<short>-edgeside-panel-eth`) and Markdown `DiagramPlan` in `mermaid-placement-by-degree` (mermaid skill, outside this pack) § Serve down.

After section edits: regenerate merged export if the project uses one (`merge_markdown.py` per hub `llm_toc`).

---

### Checklist

- [ ] `connection link*` inventory matches deploy (grep, not memory)
- [ ] `typedBy` known for every link (else state the assumption)
- [ ] Figure scoped in the `DiagramPlan`; split gate passed
- [ ] `p2c:spans` clean (`rank_span ≤ 1` except uplink)
- [ ] `p3:edges` order: spokes → chains → chords
- [ ] Legend / **Connections** table lists `link*` for traceability
- [ ] `mmdc -i <section>.md` pass
- [ ] MemNet: the coordinator handles MemNet cache updates; builders skip this.

---

### References

- [figure-rules.md](references/figure-rules.md) — figure rules and anti-patterns
- [layout-and-labels.md](references/layout-and-labels.md) — layers, legend, manual vs script IBD
- `mermaid-placement-by-degree` (mermaid skill, outside this pack) — Markdown placement
- `architecture-diagrams` (mermaid skill, outside this pack) — model-first inventory
- [interconnection-mermaid (view-doc-sync)](../sysml-outputs/references/interconnection-mermaid.md) — sync-time doc pairing
