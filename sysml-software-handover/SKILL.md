---
name: sysml-software-handover
description: Use when handing a SysML system model over to software (UML or code), setting up traceability between system requirements and software design, or reviewing whether a system-to-software handover is complete and well-scoped.
version: 1.2.0
---
# SysML to software handover and traceability (v1.2.0)

1.2.0 (2026-12-08) follows SysMLEdge good-model 2.6.0: the `«...»` marks below are SysML v1 stereotypes, and the SysML v2 section is corrected (v2 has no `trace`, `derive` or `refine` keywords).

Source: Hause and Thom, "Building Bridges Between Systems and Software with SysML and UML", INCOSE IS 2008. The methods below are generic; project specifics live in each repo's own skills.

## Core idea
Hand over the model, not just a document. Write the software requirements as SysML requirements inside the system model, traced back to their origin, so the software side gets the context and rationale that text specs usually lose. If the software team is external, export the same requirements as a document, but keep the model as the source.

## Steps
1. **Scope the model.** Write down: the question the model answers, its purpose, its extent, and how you know it is done. Agree with software where systems work stops (requirements, constraints and mandated architecture, never software design).
2. **Requirements in, requirements out.** For each software requirement (links shown as SysML v1 stereotypes; the v2 forms are in the SysML v2 mapping section):
   - SysML v1 `«trace»` from the requirement to the system element it came from.
   - SysML v1 `«deriveReqt»` for derived requirements; containment for sub-requirements.
   - SysML v1 `«verify»` from a test case.
   - The software model then links its elements to the requirement with the v1 `«satisfy»` or `«refine»`. This gives an indirect, loosely coupled link between the system and software models; avoid direct system-to-class links.
3. **Allocate.** Use allocation (forward mapping) for activities to blocks, blocks to hardware nodes, and blocks to software packages. Keep an allocation table or matrix generated from the model, not hand-written. Mark each block, port and connector with a stereotype saying whether it is hardware, software, virtual or other.
4. **Map each element kind** (expect refactoring; the mapping is never one to one):
   - Use cases: re-scope to the software level. A system-of-systems use case is not a software use case; small systems may reuse them as they are.
   - Activities: large ones map to a software use case that v1 `«refine»`s the activity; small ones map to an operation.
   - Block operations: split out the part implemented in software; one high-level operation often maps to a whole sequence diagram.
   - Events and signals: atomic, usually one to one; carry over the linked transitions and effects too.
   - State machines: a system-level state machine is the basis for lifecycle tests, not one class; lower-level ones map to controller classes.
   - Interactions (activity and sequence diagrams): drive system test sequences and required external behaviour, not internal software design.
5. **Interfaces.**
   - Standard ports with provided and required interfaces mean command or client-server control; flow down their classes as they are, and let software wrap a protocol around them.
   - For data-heavy systems, type flow ports with the root of a data-type inheritance hierarchy, so new message subtypes need no port change. Later allocate those ports to physical links (Ethernet, RS-232 and so on).
   - Give monitored quantities SI units and required precision, and name the telemetry kind (analogue, digital, counter), so software can define its conversions.
6. **Data.** Model data sets as SysML data types and generate any tables from the model, instead of tables in the back of a spec.
7. **Mandated software architectures** (legacy, IMA-style or AUTOSAR-style platforms): build a simplified copy of that architecture in the system model (for example as classes or partitions), then apply the same allocation and trace links to it. Do performance, safety and deployment analysis there, not later in software.
8. **Process.** Write down how the mapping fits the process: whether it is required or suggested, and how changes and change notes flow both ways. Problems found in software go back to systems quickly. Pilot the approach on a non-critical project first.

## Handover check
Written with SysML v1 stereotypes; read each as its v2 form from the mapping section.
- Every software requirement has a `«trace»` to its source and at least one `«verify»`.
- Every software requirement is `«satisfy»`d or `«refine»`d by a software element, or listed as open.
- Every software-allocated block appears in the allocation table, with a domain stereotype.
- Use cases are scoped to the software level.
- Port types, units and precision are stated.
- The model does not contain software design decisions it did not have to make.

## When not
- Scaffolding a SysMLEdge house tree → [sysmledge](../sysmledge/SKILL.md)
- SysMLEdge desk bind or day loop → [sysmledge](../sysmledge/SKILL.md)
- Reviewing live code against a locked model → [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md)
- Judging whether a modular family is configuration-ready → [sysml-v2-configuration-ready](../sysml-v2-configuration-ready/SKILL.md)

If the SysML task is unclear, start at [sysml-routing](../sysml-routing/SKILL.md).

## SysML v2 mapping
SysML v2 textual notation has no `«stereotype»` marks and no `trace`, `derive` or `refine` keywords. Map the v1 links like this:
- `«satisfy»` → `satisfy <req> by <element>;`. It is a design claim that still needs a verify, never "built".
- `«verify»` → a `verification def` whose `objective { verify <req>; }` names the requirement, with `metadata VerificationMethod` (`inspect`, `analyze`, `demo`, `test`).
- `«deriveReqt»` → prefer specialisation (`:>`) or nested subrequirements. The `#derivation connection` of the Requirement Derivation library (spec 9.6) is the fallback.
- `«refine»` → a `dependency` annotated with the library's `Refinement` metadata (short name `refinement`, spec 9.3.2.2.3). The exact prefix form `#refinement dependency from <a> to <b>;` is not shown in the spec examples, so parse-check it before use. A more precise requirement is `:>` or nesting instead.
- `«trace»` → a plain `dependency from <source> to <target>;`.
- `allocate` is a real v2 keyword (allocation usage).

How to write each v2 requirement (subject, `assume`/`require constraint`, `doc`, `requirementId`, verification) is in [sysmledge](../sysmledge/SKILL.md) (Writing requirements). For file-level syntax in a house v2 model, the Cursor-pack skill `sysml-traceability` covers it; this skill is the handover method.

## Pairing
- After software exists, review code against the lock → [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md)
