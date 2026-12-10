---
name: sysml-requirements
description: >-
  Load when writing or extending requirements-*.sysml (requirement defs, requirementId, SHALL doc, nested requirement usages), when a long requirement or part doc must be split into nested children, or when modeling stakeholders, goals, and use cases.
metadata:
  domain: sysml-v2
  version: "2.2"
---

# SysML requirements and stakeholders

2.1 (2026-12-08) follows SysMLEdge good-model 2.6.0 requirement rules: no v2 `derive`/`refine`/`trace` keywords, and each requirement carries subject, assume/require, doc, requirementId and a verification def.

## Requirement rules (SysMLEdge good-model 2.6.0)

Source: SysMLEdge repo, `playbooks/good-model.md` 2.6.0, section 7 (worked example there).

- **No v2 keywords `derive`, `refine` or `trace`.** Map them like this:
  - v1 `«deriveReqt»`: prefer specialisation (`requirement def B :> A;`) or nested requirement usages. The `#derivation connection` of the Requirement Derivation library (spec 9.6) is the fallback.
  - v1 `«refine»`: a `dependency` annotated with the library's `Refinement` metadata (short name `refinement`, spec 9.3.2.2.3). The prefix form `#refinement dependency from <a> to <b>;` is not shown in the spec examples, so parse-check it. A more precise requirement is `:>` or nesting.
  - v1 `«trace»`: a plain `dependency from <source> to <target>;`.
- **One claim per requirement.** "and", "or" or "unless" in the text means split it into nested subrequirements.
- **Every requirement declares a `subject`**, the part it is about. A nested one shares its parent's.
- **Text and logic:** the shall text goes in `doc`, the reason in a second `doc` line, never inside the shall text. Conditions go in `assume constraint`, obligations in `require constraint`.
- **House ID:** `attribute requirementId = "..."`, not a short name. This departs from the spec on purpose, because the product reads that attribute.
- **Verification is planned with the requirement:** a `verification def` with `objective { verify X; }` and `metadata VerificationMethod` (`inspect`, `analyze`, `demo` or `test`). A check is never written as a requirement.
- **`satisfy` is a design claim** that still needs a verify. It never means built; leave build state unset until there is evidence.
- **Boilerplate once:** state a repeated line in one requirement and cite its id; never repeat it.

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **Requirements** | `requirement def`, nested usages, long-doc decomposition, optional satisfy |
| **Stakeholders and use cases** | Stakeholder / actor parts, goal requirements, use case parts |

Satisfy and allocate coverage checks live in **sysml-traceability**.

## Mode: Requirements

Rules:

- Ask for id scheme and parent package name before bulk generation.
- Prefer nested requirement usages under an existing parent usage (same id prefix family). SysML v2 has no `refine` or `derive` keywords; use `:>` or nested usages, and the `#derivation connection` only as a fallback (see Requirement rules).
- Prose that says "refines" in a doc block is NOT a model edge. Nested usage is the hierarchy.
- Model SSOT for normative prose is `.sysml` `doc /* ... */`. MUST NOT park the primary long text only in wiki or `outputs/`.
- Long `doc` MUST nest children (one topic each). Parent `doc` SHALL stay short: purpose, SHALL / SHALL NOT list, pointers to nested requirementIds. MUST NOT treat seven labelled headings in one parent `doc` as done.
- MUST NOT invent peer-equipment or crate rail voltages as SHALLs (e.g. turbopump catalog 24 V is not lane or filament power). Unmodelled volts stay TBD.
- Satisfy lives on the parent usage (or the part that owns the theme) unless each nested child has its own `satisfy`. Nested usage alone does not create per-child satisfy.
- After edits: validate; add satisfy in deploy only when user confirms mapping.
- Load references/requirements-style-guide.md for patterns.
- When requirements mention cabling or ports, match deploy / physical names (or say "as allocated in deploy"); see sysml-traceability/references/de-facto-modeling.md.
- Do not hard-code site IPs or hostnames in skill prose or stubs -- use generic patterns (sticky MAC reservation, ordered commissioning, multi-edge octet bands).
- After substantive .sysml changes: sync the outputs requirements-traceability section via sysml-traceability / sysml-outputs. The coordinator handles MemNet cache updates; builders skip this.

**When:** New or extended **`requirements-<project>.sysml`** with **`requirement def`**, nested **requirement usages**, and optional **`satisfy`** from deploy or behaviour.

### Pipeline

1. **Ask first** -- Package name, **ID attribute** (`requirementId`), whether work is **new root** or **nested usage** under an existing parent; short names + one-line SHALL each.

2. **Hierarchy first** -- Prefer a **parent usage -> nested child usages** tree (same id prefix family). Flat new peers only when no parent fits. Child ids inherit the parent family (e.g. `PRJ-R-EI-002` -> `PRJ-R-EI-002-IV`). SysML v2 has no **`refine`** / **`derive`** keywords; nested usage or `:>` is the hierarchy, and `#derivation` is a fallback only. Doc prose that says "refines" MUST NOT be treated as a model edge.

3. **Conventions** -- [references/requirements-style-guide.md](references/requirements-style-guide.md).

4. **Generate** -- [assets/requirement-def-stub.sysml](assets/requirement-def-stub.sysml): `private import ScalarValues::String`; each **`requirement def`** with **`requirementId`**, a **`subject`**, the shall text in one **`doc /* ... */`** and the reason in a second **`doc`**, plus **`assume`** / **`require constraint`** where the requirement has conditions or obligations, and a matching **`verification def`** (`objective { verify <usage>; }` and a method). Cross-reference sibling ids in **doc** only when they clarify scope; hierarchy links belong in nested usages or `:>`.

5. **Long doc decomposition (MUST)** -- When a requirement or part needs more than a short SHALL:
   - Keep SSOT in the model `doc` blocks (parent + nested children).
   - **Parent `doc` SHALL stay short:** purpose; SHALL / SHALL NOT list; pointers to nested requirementIds. No plant novel, no first-principles essay, no multi-page TBD catalogue on the parent.
   - **Long prose MUST live on nested children** -- one topic each (e.g. `...-IV`, `...-ISO`, `...-PHY`, `...-PSU`, `...-FP` for first-principles / analysis). Labelled sections belong on the child that owns that topic.
   - MUST NOT treat seven labelled headings in one parent `doc` as done. A sectioned parent novel is still a novel -- split it.
   - MUST NOT duplicate a child SHALL on the parent once the child owns that topic.
   - MUST NOT invent unmodelled rail or setpoint volts from peer equipment or crate catalogs (catalog **24 V** is not a filament or lane-power SHALL). Leave those TBD until deploy models them.
   - Domain checks when modelling filament / RS-485 drivers: heating current is **`I_heat`** (MUST NOT call it emission); VacuumRs485Lane is a digital PSU / control rail (MUST NOT treat as MKS instrument bus unless the model says so).
   - Hand off wiki / `outputs/` summary to **sysml-outputs** (summarise + point at nested requirementIds; MUST NOT duplicate parent or child novels).

6. **Root / config** -- Ensure **`root-<project>.sysml`** imports requirements **before** deploy if satisfy resolves across packages (**sysml-new-project**).

7. **Satisfy (optional)** -- On implementing elements: **`satisfy ReqName;`** only after user maps requirement -> element. Default: satisfy the **parent usage** (theme). Add per-nested-usage satisfy (`rParent.nestedChild`) only when the user wants path-level coverage like peer subsystems; nested usage alone does not imply per-child satisfy.

8. **Verify + docs** -- **sysml-v2 MCP validate** if connected (else Grep/Read review). Hand off **sysml-traceability** / **sysml-outputs** so **`outputs/**/10-requirements-traceability.md`** (or project equivalent) shows nested requirementIds and satisfy coverage.

**Example (checkable ids):** a drive subsystem -- parent short; nested children `PRJ-R-EI-002-IV` / `-ISO` / `-PHY` / `-PSU` / `-FP`; `-FP` is analysis-only (no path satisfy by default); heating `I_heat` (not emission); 1.5 kV digital isolator; Pico 2 on shared crate RS-485 (VacuumRs485Lane; SHALL NOT invent MKS). MUST NOT invent crate **24 V** SHALLs.

## Mode: Stakeholders and use cases

Rules:

- Follow OMG SysML v2 textual syntax for any use case / objective constructs; validate with MCP.
- Prefer project package; extend only if pattern repeats across projects.
- Keep stubs minimal; user may map to full Requirements 2025 library later.

**When:** Capture **who** cares, **what** they need, and **use cases** as explicit model elements (not only prose in **`doc`** on the system part).

### Pipeline

1. **Ask first** — Stakeholder names, primary **goals** (short), **use case** titles and actors (which stakeholder or external system).

2. **Package** — Usually **`deploy-<project>.sysml`** or dedicated **`requirements-`** / **`context-`** file; align with **`root-*.sysml`** imports (**sysml-new-project**).

3. **Generate** — Fill [assets/stakeholder-use-case-stub.sysml](assets/stakeholder-use-case-stub.sysml). Minimal patterns (adjust to validator):
   - **`part def`** or **`attribute def`** for stakeholder / actor roles with **`doc /* concern */`**
   - **`requirement def`** for goals if normative (**sysml-requirements**)
   - **`part def <UseCaseName>`** with **`doc /* pre/post, actor, main success */`** for each use case
   - Optional **`part`** usages under a **system context** composite referencing stakeholders and use cases

4. **Trace** — **`doc`** cross-references or future **`satisfy`** when design implements a use case (**sysml-traceability**).

5. **Verify** — **sysml-v2 MCP validate** if connected (else Grep/Read review); fix syntax per project KerML/SysML version.

6. **Docs** — Sync **`outputs/*.md`** context / use-case section (**sysml-outputs**).

**Note:** Exact **`use case`** keywords depend on SysML v2 library imports; if tooling rejects `use case def`, model as **`part def`** + **`requirement def`** until standard profile is wired.

## History
- 2.2 (2026-12-09): project-specific example names made generic. (lane wall)
- 2.2 (2026-12-10): moved from the generic pack, 2026-12-10.
