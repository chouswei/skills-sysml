---
name: sysml-common-library
description: >-
  Load when adding or changing a reusable type in the shared libs/common library (parts, ports, flow items, connections, composites), or when a libs/common .sysml file has grown large enough that a split is being considered.
metadata:
  domain: sysml-v2
  version: "2.1"
---

# SysML common library

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **Contribute** | Add or change a shared type in `libs/common/` |
| **File scale** | Measure file size and decide whether and how to split |

## Mode: Contribute

Rules:

- **Part / port / shared item maturity:** For substantive edits to **part def**, **port def**, or shared **item def**, consider **sysml-part-reviewer** (only **under-design** may change without accompanying docs).
- Confirm user wants cross-project reuse before editing libs/common.
- After common change: validate + consider grep projects importing the package.
- Naming: [common-library-naming-detailed.md](references/common-library-naming-detailed.md) and libs/common/README.md.
- in-house PCBA, **network.sysml**, **poe_edge_computer.sysml**: [references/workspace-lib-conventions.md](references/workspace-lib-conventions.md).
- Very large common files: [sysml-common-library/SKILL.md](../sysml-common-library/SKILL.md).
- **De facto modeling** for shared parts (especially `network.sysml`): [sysml-traceability/references/de-facto-modeling.md](../sysml-traceability/references/de-facto-modeling.md) — avoid mixing **physical** and **role** port patterns on the same product class without an explicit `doc` rationale.

**When:** A type should be **reused** across projects in **`sysml-models/libs/common/`** instead of a single **`projects/<name>/`** package.

### Pipeline

0. **Optional gate** — If editing an existing shared **part**, **connector port**, or **FlowItems** entry and documentation impact is unclear, run **sysml-part-reviewer** once (libs/common changes are rarely **under-design** only).

1. **Decision** — **Common** if ≥2 projects or stable domain concept (rail, protocol port, generic link); else **project-local**.

2. **Target file** — the open repo's `sysml-models/libs/common/README.md` layout: `parts/flow_items.sysml`, `parts/hardware_ports.sysml`, `parts/network.sysml`, `connections/connections.sysml`, `composites/poe_edge_computer.sysml`, other `composites/*.sysml`. (Placement detail: [workspace-lib-conventions.md](references/workspace-lib-conventions.md).)

3. **Naming** -- [detailed rules](references/common-library-naming-detailed.md): PascalCase defs, snake_case files, no shadowing OMG names.

4. **Load order** — **FlowItems** before **hardware_ports**; **parts** before **connections** where types are referenced; document new file in README if new top-level file.

5. **Blast radius** — Use **Grep / Read** for `import.*FlowItems`, package names, and symbol usages in live `.sysml`, then the **sysml-v2 MCP** if connected (else Grep/Read) (`getSymbols`, `getDefinition`, `getReferences`, `parse`, `validate`) on the file or code just loaded. Do not use abandoned `sysmledgraph` or treat an MCP workspace URI index as model SSOT.

6. **Minimal change** — Smallest addition; avoid drive-by refactors.

6a. **Port naming consistency** — When adding or changing **COTS** blocks with many external interfaces, align with **de facto** guidance in [sysml-traceability/references/de-facto-modeling.md](../sysml-traceability/references/de-facto-modeling.md); note **site conventions** in `doc` if defaults are project-specific.

7. **Verify** — **sysml-v2 MCP validate** if connected (else Grep/Read review) with **`code`** = file contents (see [sysml-reference tool-parameters](../sysml-reference/references/tool-parameters.md)) and at least one consuming **project** `exam_model.py` / `config.yaml` load.

## Mode: File scale

Rules:

- Split on domain cohesion, not line count alone; never tear one logical package across two files for size.
- After adding a common file: update every project config.yaml that lists the common chain; grep imports.
- For edits, prefer SysML MCP scoped tools over loading full multi-kLine files.
- Use split-checklist asset before declaring a split done; refresh scale-policy audit table when thresholds change or after major growth.

**When:** **`libs/common/**/*.sysml`** sizing review, **split planning**, **LLM context** discipline, or the user asks **how big is too big**.

### Pipeline

1. **Measure** — From repo root: `python <skills-dir>/sysml-common-library/tools/count_common_sysml_lines.py --repo-root .` (or `python tools/...` from the skill folder). Compare output to [references/scale-policy.md](references/scale-policy.md). Update the **Last audit snapshot** table there after a formal review.

2. **Prefer tooling over split** — Use **Grep / Read** on live `.sysml`, then the **sysml-v2 MCP** if connected (else Grep/Read) (`getSymbols`, `getDefinition`, `getReferences`, `parse`, `validate`) on the file or code just loaded. Grep live imports and symbol usages for blast radius. Do not use abandoned `sysmledgraph` or treat an MCP workspace URI index as model SSOT. Splitting is for **maintainability**, not a substitute for MCP navigation.

3. **Decide split** — If at/above soft trigger **and** a **clear subdomain** (new package name, stable boundary, minimal cross-coupling): plan **one new file = one new package**. If no boundary, **defer**; track in `tasks/` if needed. **Part-heavy** moves: pair with **sysml-hardware** for new defs’ shape.

4. **Execute** — Follow **sysml-common-library**: naming rules, load order, minimal change. Move `part def` / `connection def` / composites as a coherent set; fix imports. **In-house PCBA / network / Poe edge** touches: [workspace-lib-conventions.md](../sysml-common-library/references/workspace-lib-conventions.md).

5. **Register** — **`model_files`** in **all** projects using common; **libs/common/README.md**; **parts/README.md** when under `parts/`.

6. **Verify** — **Validate** edited common files + ≥1 consuming project **full** `config.yaml` load.

7. **Close** — Walk [assets/split-checklist.md](assets/split-checklist.md); refresh **Last audit** in `scale-policy.md` if you ran a sizing pass.

### Pairing

- **sysml-common-library** — when/how to edit **`libs/common/`**.
- **sysml-hardware** — scaffolding moved or new part defs after a **parts/** split.
- **sysml-v2 MCP** (if connected, else Grep/Read) — validate and scoped navigation.
- **sysml-v2 MCP** (if connected, else Grep/Read) — loaded-file dependency navigation, references, and validation after moves.

### References

- [references/scale-policy.md](references/scale-policy.md) — thresholds, audit table, anti-patterns, **poe_edge** exception.
- [assets/split-checklist.md](assets/split-checklist.md) — split PR / task checklist.
- [sysml-common-library](../sysml-common-library/references/common-library-naming-detailed.md) · the open repo's `sysml-models/libs/common/README.md`

## History
- 2.1 (2026-12-10): moved from the generic pack, 2026-12-10; the in-house part-number rule is replaced by a pointer to the lane pack's part-number skill, and tracker ids are removed from examples.
