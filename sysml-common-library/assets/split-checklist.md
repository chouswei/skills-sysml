# Common lib split — checklist

Use when adding a **sibling** `.sysml` under `libs/common/` (see [scale-policy.md](../references/scale-policy.md)).

- [ ] **Name** — New `snake_case.sysml` + **one** new top-level **PascalCase** package (or documented exception).
- [ ] **Boundary** — Subdomain is **cohesive** (not “first N lines”).
- [ ] **Load order** — New file inserted in **`model_files`** after its dependencies, before consumers (the open repo's `sysml-models/libs/common/README.md`).
- [ ] **Every project** — All `sysml-models/config.yaml` that load common: updated.
- [ ] **Imports** — `private import` / qualified types fixed in common + projects.
- [ ] **Docs** — `libs/common/README.md`; `parts/README.md` if under `parts/`.
- [ ] **In-house PCBA / network / Poe edge** — If touched, [workspace-lib-conventions.md](../../sysml-common-library/references/workspace-lib-conventions.md).
- [ ] **Validate** — SysML v2 MCP **validate** on changed files + **full** project load (≥1 project).
