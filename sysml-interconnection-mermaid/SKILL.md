---
name: sysml-interconnection-mermaid
description: >-
  Tool developers only (a bot that develops the tool and cannot use Atelier or SysMLEdge): 
  Use when drawing SysML deployment interconnection / wiring Mermaid flowcharts
  (IBD-style) for in-repo reports: MemNet placement -> outputs/** -> mmdc. Primary
  for these projects; not for stakeholder D2 SVGs or general Mermaid authoring.
metadata:
  pattern: pipeline
  version: "1.0.8"
---
# SysML interconnection view (Mermaid)

**Audience: only for a bot that develops the tool and cannot use Atelier or SysMLEdge. Every other bot uses Atelier for memory and SysMLEdge for models.**

**Project primary** for IBD-style deploy / wiring figures in these projects.

**Source of truth:** model (`part`, `connection link*`, nested PCBA `link*`) -- never invent nodes or links in `.md` alone.

**Desk path:** model -> MemNet placement -> fenced Mermaid in `outputs/**` -> `mmdc`. Do **not** replace this with D2. Optional stakeholder SVG from the same inventory -> D2 architecture (the `d2-architecture` skill, if installed) only when asked. Lane choice: Diagram routing (the `diagram-routing` skill, if installed). If the SysML task is unclear (not only the diagram format), start at [sysml-routing](../sysml-routing/SKILL.md).

---


**Phase codes (gloss once; prefer plain names in prose):** `p0:types` = typedBy / intent classification; `p2c:spans` = placement span audit (`rank_span`); `p3:edges` = edge-order pass (spokes, chains, chords, uplinks); `p5:review` = mmdc validation / layout review; `p6:settle` = MemNet settle after materialise.

## When to use

| User intent | This skill |
|-------------|------------|
| Interconnection view, wiring diagram, IBD-style deploy figure in report | **Yes** -- primary |
| Behaviour sequence / state machine | **No** -- Mermaid diagrams (the `mermaid` skill, if installed) behaviour refs |
| Stakeholder architecture SVG (slides / external) | **No** -- D2 architecture (the `d2-architecture` skill, if installed) after same model inventory |
| SysML MCP preview / validate only | **No** -- mcp-sysml-v2 |
| Full report section prose + tables | Pair `system-design-report-generator` (skills-eng) |

---

## Skill stack (load order)

1. **`sysml-modeling-workflow`** (skills-sysml) -- if `.sysml` also changes this turn
2. **`memnet-sysml-documentation`** (the MemNet skills, if installed) -- `TSK_diagram_*` wire, `typedBy`, `figure_includes` / `figure_uses`
3. **This skill** -- interconnection pipeline below
4. **mmdc** -- validate fenced blocks in section `.md` before done

Serve down: Markdown `DiagramPlan` tables per `../mermaid/references/mermaid-placement-by-degree.md` -- Serve down; backfill MemNet before materialise.

---

## Pipeline (mandatory)

```text
1. Inventory   config.yaml deployment_part -> rg "connection link" in deploy-*.sysml
2. Classify    typedBy / intent bucket per link (L2, power, control, field) -- p0:types
3. Split       one intent family per figure (<=6 nodes, hub degree <=6) -- split gate
4. Scope       MemNet TSK_diagram_<figureId> -- figure_includes / figure_uses -- p1:scope
5. Place       anchor, ranks, mates, lanes, rank_span audit -- p2 / p2b / p2c
6. Edge order  spokes -> chains -> chords -> uplinks -- p3:edges
7. Materialise patch section .md (%% figure-id); legend + Connections table -- p4
8. Validate    mmdc -i <section>.md -- p5:review (max 2 layout iterations on graph only)
```

**Rule:** Steps 1--6 touch **MemNet only** (or Markdown placement tables in-prompt). Do **not** hand-edit fenced Mermaid until pre-materialise gate passes.

On layout failure: rewind **p2/p3** on graph -- never patch crossings in `.md`.

---

## Figure rules (summary)

| Rule | Detail |
|------|--------|
| **Nodes** | Part **usage** names from deploy (e.g. `edgeSwitch`, `ioBoard`) |
| **Edges** | Short canvas token (`P1`, `24 V`, `HDMI`); full `link*` in legend or table |
| **Labels** | ASCII, single line in edge labels -- mermaid edge-label-parser-safety |
| **Layers** | `subgraph` per composite or intent band (core LAN / field / plant) |
| **Star hub** | Anchor = max degree; leaves + mates at leaf rank; HDMI/mate chord **last** |
| **Power chain** | Source rank 0 -> +1 per hop along `-->` |
| **Uplink** | Only edge allowed `rank_span > 1`; declare **last** |
| **Nested PCBA** | Internal links from `part def`; boundary links from deploy |
| **Title** | First line `%% <figureId>` matching MemNet `TSK_diagram_*` |

Full placement: `../mermaid/references/mermaid-placement-by-degree.md`.  
Model inventory: `../mermaid/references/architecture-diagrams.md`.  
Viewport: `../mermaid/references/viewport-and-layout.md`.

---

## Section file pattern

Typical path: `outputs/system-design-report/04-interconnection.md`.

Each figure: heading -> fenced `mermaid` with `%% <figureId>` first line -> one-line legend mapping short tokens to `link*`.

**Worked example:** a project's `04-interconnection.md` (one single-intent uplink figure).

After section edits: regenerate merged export if the project uses one (`merge_markdown.py` per hub `llm_toc`).

---

## Checklist

- [ ] `connection link*` inventory matches deploy (grep, not memory)
- [ ] `typedBy` on `@CON` (or backfill + `@CLM` assumptions)
- [ ] `TSK_diagram_*` scoped; split gate passed
- [ ] `p2c:spans` clean (`rank_span <= 1` except uplink)
- [ ] `p3:edges` order: spokes -> chains -> chords
- [ ] Legend / **Connections** table lists `link*` for traceability
- [ ] `mmdc -i <section>.md` pass
- [ ] Rendered figure passes layout-review
- [ ] MemNet `p6:settle` + report `@CLM` if serve up (`system-design-report-generator`)

---

## Done

Every checklist item passes, including a clean `mmdc` validation and layout-review on the rendered figure.

## Anti-patterns

| Bad | Good |
|-----|------|
| Draw from screenshot / memory | Inventory deploy + warm MemNet `@CON` |
| One figure mixing L2 + power + GPIO | Split by `typedBy` intent |
| Mate (HDMI) at rank 2 in star | Mates at **leaf rank**, chord last |
| Unicode arrows in edge labels | ASCII tokens + legend |
| Edit `.md` before placement graph | `TSK_diagram_*` or Markdown plan first |
| Replace report Mermaid with D2 by default | Mermaid in-repo; D2 only for stakeholder SVG |

---

## References

- `references/layout-and-labels.md` -- layers, legend, manual vs script IBD
- mermaid-placement-by-degree -- MemNet / Markdown placement
- architecture-diagrams -- model-first inventory
- Diagram routing (the `diagram-routing` skill, if installed) -- Mermaid vs D2 lane

## History
- 1.0.8: method-only pass: removed the repeated audience line, a stray old history note under the title and a duplicate diagram-routing reference; checklist and Done add a layout-review pointer for the rendered figure (owner card t602s2864).
- 1.0.7 (2026-12-11): marked for tool developers only, with an audience line and a description prefix (owner card t529s2479).
- 1.0.5 (2026-12-09): project-specific example names in the references made generic.
- 1.0.6 (2026-12-10): pack pointers name the split repos; the two skill ids that never existed are replaced by system-design-report-generator and memnet-sysml-documentation.
