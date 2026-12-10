---
name: sysml-new-project
description: >-
  Load when creating a new SysML v2 project tree (sysml-models/, config.yaml, model files, READMEs,
  indexes), when writing or fixing root-<project>.sysml and the config.yaml model_files load order,
  when a model fails to load with unresolved types or import errors, or when opening a SysMLEdgePrj-*
  repo for the first time (submodules, project.toml identity, README source-of-truth line, rev_status).
metadata:
  pattern: pipeline
  domain: sysml-v2
  version: "2.0"
  pairs_with: [sysml-modeling-workflow, sysml-requirements, sysml-connections, sysml-refactorer]
token_guardrails: |
  - Ask for project slug, one-line purpose, and requirement ID prefix before bulk generation unless the user gave them.
  - Default tree is sysml-models/ unless the open repo's AGENTS.md names another root.
  - Use an existing project config.yaml as the OMG Kernel template; do not invent library paths; never reorder OMG kernel paths casually.
  - Root file is always last in model_files. Change one file or one import at a time when fixing load order, and re-validate after each step.
  - Open gate: do not invent projectId or desk id; do not call openProject; do not write model files.
  - Commit or push only when the user asks.
---

# SysML new project, root config, and repo open

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **Scaffold** | Greenfield `sysml-models/` tree for a new project |
| **Root and config** | `root-*.sysml` or `config.yaml` out of sync, missing imports |
| **Import order** | Model fails to load, unresolved types, suspected `model_files` order problem |
| **Open gate** | First open of a `SysMLEdgePrj-*` repo: identity, submodules, SysMLEdge MCP status |

Where the model lives (repo files vs SysMLEdge desk) is decided by the README rule in **sysml-modeling-workflow**. A new tree under `sysml-models/` is the repo-based model until a desk is bound. After scaffold, use one specialist (for example **sysml-requirements** or **sysml-connections**) for content.

## Mode: Scaffold

### Before you scaffold

Confirm with the user (or infer from the request):

| field | rule |
|-------|------|
| `root` | `sysml-models/` (or the root named in the open repo's `AGENTS.md`) |
| `slug` | kebab-case folder / file prefix e.g. `delta-datacentre-heat-exchange-unit-test-bench` |
| `purpose` | One sentence for README and config comment |
| `req_id_prefix` | Project-specific e.g. `DDCHXU-R1` not generic `R1` unless agreed |
| `package_prefix` | Short PascalCase e.g. `DeltaDCHXU` for `DeltaDCHXUConnections` etc. |
| `libs_common` | Only if deploy uses NI catalog or shared ports `sbrio-9651-carrier-board`; else Kernel+ISQ/SI `temperature-iv-curve` |
| `hardware` | Optional `hardware/<slug>/` via repo `hardware-custom-pcba-workflow` when PCBA in scope |
For ambiguous scope or a roadmap, plan with the user first, or state planning **skipped** per **sysml-modeling-workflow**.

### Pipeline

Copy this checklist and track progress:

```
- [ ] 1. Create model root + models/ + outputs/ (+ proposals/ on house tree)
- [ ] 2. config.yaml (OMG chain + project model_files, root last)
- [ ] 3. connections-*.sysml (if deploy has links)
- [ ] 4. requirements-*.sysml (optional but typical)
- [ ] 5. deploy-*.sysml (parts + system composite)
- [ ] 6. behaviour-*.sysml (optional)
- [ ] 7. root-*.sysml (imports only)
- [ ] 8. Project README + outputs/README.md
- [ ] 9. Repo indexes (README, AGENTS, optional DOCS_INDEX)
- [ ] 10. Validate / visualize smoke test
- [ ] 11-12. MemNet: the coordinator handles MemNet cache updates; builders skip this.
```

#### 1. Folder layout

House default tree: [references/scaffold-tree.md](references/scaffold-tree.md).

**File names:** lowercase, hyphens; prefix matches slug: `deploy-<slug>.sysml`.

#### 2. config.yaml

- Copy **`model_files`** OMG block from an existing project `config.yaml` (e.g. temperature-iv-curve or a system-repo `sysml-models/config.yaml`).
- Adjust **relative library paths** for the chosen root (for example `sysml-models/`).
- Set top comment to project purpose.
- List project files in dependency order; **`root-<slug>.sysml` last** ([load-order](references/load-order.md)).

Typical order: `connections` -> `requirements` -> `deploy` -> `behaviour` -> `root`.

#### 3-7. Model files

| file | skill |
|------|-------|
| `connections-*` | `sysml-connections` / `sysml-software` / `sysml-hardware` |
| `requirements-*` | `sysml-requirements` |
| `deploy-*` | `sysml-hardware` / `sysml-software` / `sysml-decomposition` |
| `behaviour-*` | `sysml-behaviour-generator` |
| `root-*` | `sysml-new-project` stub `assets/root-package-stub.sysml` |
**Root package** imports all project packages; no deploy logic in root.

**satisfy:** Add on system **`part def`** only after requirement defs exist and names are agreed.

#### 8. READMEs

- **Project README:** purpose, model file table (file -> package), validate commands, req ID table if any.
- **outputs/README.md:** model-first note, pointer to **sysml-outputs**.
- **proposals/README.md** (house tree): agents propose only; human Save is SSOT. See **sysml-modeling-workflow**.

Do **not** put project docs under repo `docs/` when the workspace defines **sysml-docs-outputs**.

#### 9. Repo indexes

Add one row each to the files that exist:

- `sysml-models/README.md` (or create it), repo root `README.md`, `AGENTS.md` project-paths table, `docs/DOCS_INDEX.md` if present

Match existing table style; link to the model-root README.

#### 10. Verify

sysml-v2 MCP validate if connected (else Grep/Read review) on edited files. After a human Save on a SysMLEdge repo, `rev_status` must bind (see **sysml-modeling-workflow**).

#### 11-12. MemNet

The coordinator handles MemNet cache updates; builders skip this.

### Optional follow-ups

| need | skill |
|------|-------|
| SysMLEdge day loop / propose-only | `sysml-modeling-workflow` |
| system design report `outputs/` | `sysml-outputs` |
| custom PCBA `hardware/` | `hardware-custom-pcba-workflow` (repo skill when present) |
| shared part `libs/common/` | `sysml-common-library` |
### Rename later

Use **`git mv`** for folder and `*-*.sysml` files; update `config.yaml`, README paths, and indexes in one commit.

## Mode: Root and config

1. **Template** — Copy **`model_files`** head from an existing project (any existing project `config.yaml` in the repo) for OMG Kernel + ISQ/SI + common `parts/` chain.

2. **Project packages** — List **`requirements-`**, **`connections-`** (if any), **`deploy-`**, **`behaviour-`** in dependency order: requirements before deploy if deploy references reqs; deploy before behaviour if behaviour imports deploy.

3. **Root file** — [assets/root-package-stub.sysml](assets/root-package-stub.sysml): **`package Project<Name> { private import … }`** only; rename main deploy package import to match your deploy file (stub shows `ProjectNameMain`).

4. **config.yaml** — **`model_dir: models`**; **`model_files`** ends with **`models/root-<project>.sysml`**.

5. **Verify** — **sysml-v2 MCP validate** if connected (else Grep/Read review) (or project load) with full file list.

6. **Register in docs** — For a **new** project folder: [references/new-project-index-updates.md](references/new-project-index-updates.md).

## Mode: Import order

1. **Read** — **`config.yaml`**: `model_dir`, full **`model_files`** list. Note which file fails (tool error, first diagnostic, or user pointer).

2. **Check chain** — Compare to [references/import-order-diagnosis.md](references/import-order-diagnosis.md) and [load-order.md](references/load-order.md). Flag: **root not last**, **deploy before requirements** (when deploy references reqs), **connections** after parts that use connection defs, **FlowItems** / **hardware_ports** order in common.

3. **Import closure** — For the failing file, use **Grep / Read** on live `.sysml` for **`private import`** / **`import`**; confirm every referenced package is loaded **earlier** in **`model_files`** (or re-exported). For symbol checks, use the **sysml-v2 MCP** if connected (else Grep/Read) (`getSymbols`, `getDefinition`, `getReferences`, `parse`, `validate`) on the file or code just loaded. Do not use abandoned `sysmledgraph` or treat an MCP workspace URI index as model SSOT.

4. **Edit** — Reorder **`model_files`** or add **`private import`** in **`root-*.sysml`** / package file per project conventions; keep paths correct relative to **`model_dir`**.

5. **Verify** — sysml-v2 MCP validate if connected (else Grep/Read review); the repo's model check script (for example `exam_model.py --project <slug>`) if it has one.

6. **Escalate** — If structure is missing (no root package, empty project): hand off to **sysml-new-project**.

**Cross-file renames / splits:** Unresolved symbols may be **stale paths** or **missing imports** after a refactor — pair with **sysml-refactorer** when the root cause is coordinated renames, not **`model_files`** order alone.

## Mode: Open gate (SysMLEdgePrj-* repos)

Record identity, submodule state, and SysMLEdge MCP status, then hand off. Do not write model files in this mode.

1. **Classify**: continue only when the git repo root directory name matches `SysMLEdgePrj-*`. Any other model-based project repo is repo-based: stop and follow that repo's `AGENTS.md`.
2. **Submodules**: if `.gitmodules` exists, run `git submodule update --init --recursive` from the repo root and record the exit code. Do not delete or re-point a submodule to force success.
3. **Identity**: read `project.toml`. If `[project].desk_id` is set, it names the SysMLEdge desk; otherwise `[project].name` is the projectId. `[project].repo` must equal the directory name (report a mismatch; rename nothing). Read `README.md` for the SSOT kind (repo-based or SysMLEdge-based); a missing line is a gap. Read `AGENT-CONTEXT.md` when present.
4. **Layout**: check [references/layout.md](references/layout.md); record missing paths; do not create them.
5. **SysMLEdge MCP status**: call `rev_status` with that desk id / projectId. Do not call `openProject`.
6. **Hand off**: modelling continues in **sysml-modeling-workflow**. If the repo ships its own skill overlay (for example under `.cursor/skills/` or `.claude/skills/`), follow it after this gate.
7. **Report**: fill [assets/open-report-template.md](assets/open-report-template.md).

Principles: [references/core-repo-principles.md](references/core-repo-principles.md). The open repo's `AGENTS.md` wins for that tree's packages and part paths.

## Reference

- File manifest and naming examples: [references/new-project-checklist.md](references/new-project-checklist.md)
- Scaffold tree: [references/scaffold-tree.md](references/scaffold-tree.md)
- Load order: [references/load-order.md](references/load-order.md)
- Import-order diagnosis: [references/import-order-diagnosis.md](references/import-order-diagnosis.md)
- New project index updates: [references/new-project-index-updates.md](references/new-project-index-updates.md)
- Root package stub: [assets/root-package-stub.sysml](assets/root-package-stub.sysml)
