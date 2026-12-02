---
name: sysml-v2-configuration-ready
description: >-
  Use when judging or building whether a modular SysML v2 system model is
  configuration-ready: explicit variation points, admissible variants,
  constraints, project configurations, and physical individuals, assessed
  against completeness states (incomplete / complete-invalid / complete-valid).
metadata:
  pattern: pipeline
  version: 1.0.0
---
# SysML v2 configuration-ready models (v1.0.0)

Source: Hüls et al., "Modeling Modular System Architectures with SysML v2: Towards Configuration-Ready System Models", DfX 2026, DOI 10.35199/dfx2026.28. The methods below are generic; project specifics live in each repo's own skills.

## Definition
A modular system model is **configuration-ready** if it provides an explicit, internally consistent, and machine-accessible representation of the modular solution space and of the information needed to derive, assess, and trace project-specific configurations.

Configuration readiness is a property of the **represented information**, not of a configuration algorithm. The model does not have to select or optimize solutions. It must make elements, variation points, admissible alternatives, requirements, and constraints accessible to a later configuration process.

## Checklist (R1–R6)
| ID | Requirement | Ask |
|----|-------------|-----|
| R1 | Explicit semantics and identity | Are reusable definitions, contextual usages, selectable variants, project configurations, and physical individuals distinct and uniquely identifiable? |
| R2 | Hierarchical modular architecture and explicit interfaces | Are systems, modules, compositions, multiplicities, typed properties, and configuration-relevant interfaces represented? |
| R3 | Explicit variability and constrained solution space | Are variation points, admissible alternatives, cardinalities, compatibility, requires/excludes, and other constraints explicit? |
| R4 | Requirements-driven configuration and traceability | Are project requirements parameterizable and traced to affected architecture elements, properties, decisions, analyses, and verification? |
| R5 | Assessable completeness and validity | Can a process distinguish incomplete, complete-invalid, and complete-valid configurations from selected elements, parameter values, aggregated properties, and constraints? |
| R6 | Machine accessibility, authority, and explainability | Are identifiers and machine interfaces stable? For derived copies, is the authoritative source named? Can decisions and violations be traced to originating elements and constraints? |

## Four levels
Semantic responsibilities, not a required file layout:

1. **Domain foundation** — shared vocabulary and abstract types (components, modules, interfaces, units).
2. **Modular architecture** — reusable family structure: roles, compositions, multiplicities, interfaces. Roles that need a choice are variation points. Do not name the concrete products that fill them here.
3. **Technical variants** — reusable solutions that may fill those roles, with properties, interfaces, internals, and local constraints.
4. **Project configurations and physical individuals** — a design configuration records selected variants and parameter values against project requirements. A physical individual is a uniquely identifiable realized object (serial numbers, test results). Do not treat a reusable configuration as one manufactured exemplar.

Level 1 types the architecture at Level 2. Level 3 stocks its variation points. Level 4 records selection and realization. Constraints may act within a level or across levels.

## Concept → SysML v2 (Table 2)
| Concept | SysML v2 |
|---------|----------|
| Abstract component or module type | `abstract part def` |
| Modular system architecture | `part def` containing interconnected `part usage`s |
| Architecture role | `part usage` |
| Variation point | `variation part usage` |
| Technical variant | specialized `part def` |
| Admissible alternative | `variant part usage` typed by a catalog definition |
| Property | typed `attribute` usage |
| Interface | `port def` / `port usage` |
| Configuration rule | `constraint def` / `constraint usage` |
| Reusable requirement | `requirement def` |
| Project requirement | `requirement usage` |
| Design configuration | `part def` that specializes the architecture and redefines its variation points |
| Physical exemplar | `individual part def` |

A Level 3 variant is a specialized `part def`. Its admissibility at a Level 2 role is a `variant part usage` inside that variation point, typed by the reusable variant. A Level 4 configuration specializes the architecture and redefines each variation point by assigning a selected variant. It is complete when every mandatory variation point and required parameter is resolved.

## Completeness states
Distinguish **incomplete** (a mandatory variation point or required parameter is unresolved), **complete-invalid** (everything required is chosen, but a constraint or compatibility rule fails, including a selection outside the admissible set), and **complete-valid** (mandatory points and parameters resolved, and applicable constraints hold).

## Authority
When external databases or configurators are used, the SysML v2 model stays authoritative for architecture, variants, requirements, and constraints. Operational copies and proposed changes must keep references to their originating model elements and be validated before they are written back into the model.

## Shape (illustrative)
Omitted constraint and requirement bodies are not executable evidence. Names are generic; the syntax follows the source paper's Figure 2 excerpt.

```sysml
abstract part def DomainElement;
port def DataPort;
abstract part def RoleModule {
  attribute resourceDemand : Real;
  port dataOut : DataPort;
}

part def ProductFamily :> DomainElement {
  variation part slot : RoleChoices [1];
  part otherRole : OtherModule [1];
  assert constraint resourceBalance { ... }
}

part def VariantA :> RoleModule;
part def VariantB :> RoleModule;
variation part def RoleChoices :> RoleModule {
  variant part variantA : VariantA;
  variant part variantB : VariantB;
}

part def ConfigurationA :> ProductFamily {
  attribute configurationId = "CFG-001";
  attribute sourceModelVersion = "v1.0";
  part :>> slot = slot::variantA;
}
requirement resourceLimit { ... }
individual part def unit_SN_001 :> ConfigurationA;
```

## When not
- Handing the system model to software or UML → [sysml-software-handover](../sysml-software-handover/SKILL.md)
- Reviewing live code against a locked model → [ssot-lock-gap-review](../ssot-lock-gap-review/SKILL.md)
- Scaffolding a SysMLEdge house tree, or desk bind / day loop → [sysmledge](../sysmledge/SKILL.md)
- Choosing a diagram language → diagram-routing (the `diagram-routing` skill, if installed)

If the SysML task is unclear, start at [sysml-routing](../sysml-routing/SKILL.md).
