---
name: sysml-v2-llm-authoring
description: >-
  Use when an LLM run writes SysML v2 textual notation from a natural-language
  specification: extract a structured list and a task tree, build a
  fixed-template skeleton (not free-form), generate bottom-up, syntax-check
  during generation, then check the code against the task cards. Parser-clean
  is syntax only; house semantic review is separate.
metadata:
  pattern: pipeline
  version: 1.3.1
---
# SysML v2 LLM authoring (v1.3.1)

1.3.0 (2026-12-10) follows SysMLEdge playbook 2.8.0: points to the firmware, software and hardware chapters, and says a clean syntax check does not cover units, ranges, budgets or pins.

1.2.0 (2026-12-08) follows SysMLEdge good-model 2.6.0: requirement skeletons and the task-card check use the requirement rules.

Sources: Bouamra et al., "SysTemp: A Multi-Agent System for Template-Based Generation of SysML v2", arXiv:2506.21608, 2025; Liu et al., "MAS4SysML: A Multi-Agent Framework for SysML v2 Model Generation from Natural Language", JoVE 70395, doi:10.3791/70395. The methods below are generic; project specifics live in each repo's own skills.

One run may play four roles in order: **specifier**, **template builder**, **writer**, and **parser**. Do not name or pin a model. Do not write SysML v2 free-form.

## Evidence
- SysTemp is small (five scenarios). With a template skeleton, four of five runs reached a parser-clean model; without one, only one of five did. Treat that as a reason to keep the skeleton, not as a guarantee.
- MAS4SysML evaluates five task types (requirements, use cases, structure, parametrics, state machines). On their own dataset they report average syntax errors of 2.63 and semantic similarity of 0.91. These figures come from the paper's own data, not an independent check.

## Steps
1. **Specify.** Extract the natural-language spec into a structured list: package, parts, attributes (each with units), constraints, and requirements. Also break the modelling ask into a **task tree**, with one structured task card per node: scope, elements, constraints, and dependencies. Do not invent items the spec does not state. Record gaps as open questions, not as filled values. How much to put in the model is in [sysmledge](../sysmledge/SKILL.md) (How much detail), which follows the product playbook `good-model`; the requirement rules are in [sysmledge](../sysmledge/SKILL.md) (Writing requirements). For firmware, software or hardware, read the matching playbook chapter first (`software-firmware-model`, `model-as-compiler-input`, `hardware-model`; see sysmledge, Model chapters). Before code is generated from the model, write its implicit invariants as constraints and its implicit state machines explicitly: a closed event set, every transition row, and what an unlisted event does.
2. **Skeleton.** Build a syntactically correct SysML v2 skeleton from **fixed templates**, not free-form text. A typical shape is `package` → `part` / `requirement` → `attribute` (value and units; time units are `s`, `min`, `h`, `d` only) → `constraint`. A requirement skeleton has a `subject`, a `doc` slot for the shall text and one for the reason, `assume constraint` and `require constraint` slots, `attribute requirementId`, and a matching `satisfy` and `verification def` stub. For a configuration-ready modular family, the skeleton follows the four levels in [sysml-v2-configuration-ready](../sysml-v2-configuration-ready/SKILL.md) (domain foundation, modular architecture, technical variants, project configurations and physical individuals). The template builder must not fill values yet.
3. **Generate bottom-up.** The writer completes the skeleton from the structured list and the task cards, **leaves first**, then parents. Fill attributes, units, constraint bodies, and requirement `doc` (one claim each; split on "and", "or" or "unless"; the reason in its own `doc`). Do not add or remove requirements, and do not change the skeleton's structure.
4. **Syntax-check during generation.** Check each generated node with the official SysML v2 validation environment (or the repo wrapper around it). Feed every error back with its location and repair before moving on. A clean check is syntax and name resolution only; it does not cover units, ranges, budgets, pins or doc-only facts (sysmledge, What the engine does not check).
5. **Task-card semantic check.** After generation, compare the code with each task card's scope, elements, constraints, and dependencies. Repair any mismatch, including a requirement without a `subject`, a `satisfy` without a verify, or a repeated boilerplate line. This check is "code vs the cards," not a covered lock.
6. **One repair budget.** Set a single fixed repair budget before either loop starts (SysTemp looked at about five parser rounds; MAS4SysML also caps repairs). That budget covers both the syntax loop and the task-card semantic-repair loop. If it runs out and errors or mismatches remain, write a blocker listing them and stop.
7. **House meaning is separate.** A file that parses clean and matches its task cards is still not a covered lock. Semantic review of live code against a locked model stays with [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md) or the bot that owns the model.

## When not
- Judging whether a modular family is configuration-ready (the four-level method itself) → [sysml-v2-configuration-ready](../sysml-v2-configuration-ready/SKILL.md)
- Handing a system model to software or UML → [sysml-software-handover](../sysml-software-handover/SKILL.md)
- Reviewing live code against a locked model → [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md)
- Scaffolding a SysMLEdge house tree, or desk bind / day loop → [sysmledge](../sysmledge/SKILL.md)

If the SysML task is unclear, start at [sysml-routing](../sysml-routing/SKILL.md).

## History
- 1.3.1: Specify: before code is generated from the model, write its implicit invariants as constraints and its implicit state machines explicitly (owner card t587s2790).
