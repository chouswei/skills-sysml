# New house project (sysmledge 1.0.1)

Part of sysmledge; its SKILL.md rules govern.

Use when scaffolding a greenfield house SysML tree for a SysMLEdge desk (`sysml-models/`). Not for fixing load order only, and not for drawing diagrams only.

**Not** the Cursor-pack scaffold of `sysml-v2-models/projects/` (that pack skill kept the old name `sysml-new-project`).

If the SysML task is unclear, start at [sysml-routing](../../sysml-routing/SKILL.md).

**SSOT note:** declare the repo's mode in its repo skills first (SKILL.md "Source of truth (per repo)"). In repo-SSOT mode this tree is the canonical model and the desk is its bound working projection; in SysMLEdge mode the hosted graph is the working truth and this tree is the backup export. If the project will live on SysMLEdge, start the desk with SKILL.md "Blank project", then import through `stageDelta`. After that, change the model through staging and a human-gated Save (`saveDesk`), then the backup export PR back into this tree. Do not keep a second editable copy.

**House path:** `sysml-models/`. Use legacy `sysml-v2-models/projects/<slug>/` only if the user names that repo.

## Before you scaffold

| field | rule |
|-------|------|
| `slug` | kebab-case project id |
| `purpose` | one sentence |
| `req_id_prefix` | project-specific |
| `package_prefix` | short PascalCase |

## Layout

```
sysml-models/
├── models/            # graph ship (with top-level applied/*.sysml after merges)
│   ├── connections-<slug>.sysml
│   ├── requirements-<slug>.sysml
│   ├── deploy-<slug>.sysml
│   ├── behaviour-<slug>.sysml
│   └── root-<slug>.sysml   # private imports only; last in load order
├── applied/           # written only by Save (saveDesk)
└── proposals/         # written only by staging (stageEdit / stageDelta)
```

Declare each named member in exactly one file. Reopening a package in another file is fine, but declaring a member twice is a `cue_conflict`.

Write the text by references/writing-sysml.md: `private import` (a bare `import` no longer parses), no keywords as names (`exit`, `end`, `in`, ...), ISQ/SI units and not `String` placeholders.

## Pipeline

1. Scaffold the files, then add a README and a config/load list if the repo uses one (root last).
2. Validate with SysML LSP / `sysml-v2` locally. Once on a desk, use `stageDelta` `dryRun` (build) and `validateModel` (the engine's checks only; see SKILL.md, What the engine does not check).
3. Content skills, one view at a time. Diagrams are viz only and never invent SSOT.

## Follow-ups

| need | skill |
|------|-------|
| Desk day loop | SKILL.md "Change loop" |
| Hand the model to software | [sysml-software-handover](../../sysml-software-handover/SKILL.md) |
| Review code against the lock | [ssot-lock-gap-review](../../ssot-lock-gap-review/SKILL.md) |
| Configuration-ready modular family | [sysml-v2-configuration-ready](../../sysml-v2-configuration-ready/SKILL.md) |
| Diagrams | diagram-routing (the `diagram-routing` skill, if installed) |
