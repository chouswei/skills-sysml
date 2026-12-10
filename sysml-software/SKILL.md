---
name: sysml-software
description: >-
  Load when adding or changing a software part def (thread, state machine, service, composite), a logical software port or connection def between software parts, or a flow item def (item def payloads in flow_items.sysml or a project package).
metadata:
  domain: sysml-v2
  version: "2.1"
---

# SysML software parts, logical ports, and flow items

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **Software part** | Thread, state-machine, service, or composite `part def` |
| **Software port** | Logical `port def` + `connection def` for data, command, or event flow |
| **Flow item** | `item def` payloads carried on ports or actions |

Usual order: port and item types, then the part.

## Mode: Software part

Rules:

- The coordinator handles MemNet cache updates; builders skip this.

1. **Ask first** — If missing: part name, role (thread/state-machine/service/composite), ports (names and types), optional attributes (rate, baud), nested parts for composites — ask user. One short question per gap.
2. Load `references/part-style-guide.md` for naming, structure, and attribute patterns.
3. Load `assets/part-def-template.sysml` for required structure.
4. Ensure port and connection types exist (use sysml-software first if needed).
5. Fill template; part def must appear; doc, ports, and optional attributes required.
6. Return **only** the completed SysML part definition(s) (ready to insert into deploy package) unless user asked for commentary.

### Pairing

- **sysml-part-reviewer** — before changing baselined or unclear-maturity software parts.
- **sysml-software** — port and connection types before this part def.
- **sysml-software** — logical payloads on software ports when needed.
- **sysml-traceability** — software to hardware after deploy shape exists.
- **sysml-outputs** — after **well-design** changes when the project keeps behaviour/deploy docs in `outputs/`.

### Inputs to gather

- **Part name** (e.g. CameraThread, QpdThread, PatApplicationStateMachine)
- **Role** — thread, state machine, service, composite
- **Ports** — name, type (e.g. SoftwareDataOutPort, StateCommandInPort), direction
- **Attributes** (optional) — e.g. imageRateHz, positionUpdateRateHz, hostUartBaud
- **Nested parts** (for composites) — member names and types, connections between them

### Post-generation

1. Insert defs into project deploy or behaviour package
2. Add `allocate` statements if part runs on hardware
3. Add `connect` in composite or parent block for data flow
4. Validate: sysml-v2 MCP validate if connected (else Grep/Read review)

## Mode: Software port

1. **Ask first** — If missing: interface name, flow kind (data / command / event), producer/consumer roles, optional item type — ask user. One short question per gap.
2. Load `references/port-style-guide.md` for naming, structure, and connection patterns.
3. Load `assets/port-def-template.sysml` for required structure.
4. Fill template; port pair (Out/In) and connection def must appear.
5. Return **only** the completed SysML port and connection definitions (ready to insert into deploy package) unless user asked for commentary.

### Inputs to gather

- **Interface name** (e.g. SoftwareData, StateCommand, ImageFrame)
- **Flow kind** — data, command, event (affects doc text)
- **Connection end roles** — e.g. `source`/`sink`, `fromStateMachine`/`toComponent`, `producer`/`consumer`
- **Item type** (optional) — FlowItems type when port conveys explicit item (e.g. Power3V3); omit for pure logical flow

### Post-generation

1. Insert defs into project deploy package (e.g. `deploy-<project>.sysml`)
2. Add ports to part defs (threads, state machines) as needed
3. Add `connect` statements for the new connection def
4. Validate: sysml-v2 MCP validate if connected (else Grep/Read review)

## Mode: Flow item

Rules:

- Prefer extending FlowItems only for repo-wide reuse; ask before editing libs/common.
- After edits: SysML v2 MCP validate; match load order (FlowItems before ports that reference items).
- Load references/item-style-guide.md when generating; keep snippets small.

**When:** User needs **`item def`** types for **what flows** on connections, through ports (**`in item` / `out item`**), or in **actions** (**`in item` / `out item`** on action parameters).

### Pipeline

1. **Ask first** — If missing: **item name(s)** (PascalCase), **semantic** (power / logical document / signal / composite), **home** (common `FlowItems` vs **project package**), **attributes** (optional quantities with ISQ/SI), **nested sub-items** (e.g. PoE). One short question per gap.

2. **Placement** — Read [references/item-style-guide.md](references/item-style-guide.md):
   - **Shared physical/logical flow items** (e.g. new nominal rail, reusable payload type) -> extend house **`sysml-models/libs/common/parts/flow_items.sysml`** only with user confirmation and library review.
   - **Project-specific** (e.g. `DevelopmentPlan`, domain messages) → **`deploy-*.sysml`** or **`behaviour-*.sysml`** in the project package.

3. **Generate** — Use [assets/item-def-stub.sysml](assets/item-def-stub.sysml). Each item: **`item def Name { doc /* ... */ }`**; optional **`attribute`** with **`ElectricPotentialDifferenceValue`** etc. when physical; **nested `item`** for composite items.

4. **Bind to ports** — On connection/port defs that convey the item, add **`in item` / `out item`** with the new type (see `QwiicMasterSourcePort` in `hardware_ports.sysml`). Ensure **imports** include the package that defines the item.

5. **Connection doc** — If using **`SharedConnections`**, align **`doc /* ... */`** on **`connection def`** with conveyed item (pattern in `connections.sysml` for PoE, power).

6. **Verify** — **sysml-v2 MCP validate** if connected (else Grep/Read review). If **`flow_items.sysml`** changed, confirm **config.yaml** load order: **ISQ, SI** before **flow_items**, then **hardware_ports**.

### Pairing

- **sysml-connections** — when new items accompany new **connection def** or port typing.
- **sysml-behaviour-generator** — **`in item` / `out item`** on actions in behaviour packages.
- **sysml-software** — logical software flow types before binding items to software ports (project convention).
- **sysml-part-reviewer** — when items are tied to **well-design** or **COTS** interfaces; changing shared **FlowItems** may need the doc gate (often **well-design**).

**Repo:** house `sysml-models/libs/common/parts/flow_items.sysml` · `sysml-common-library`

## History
- 2.1 (2026-12-09): project-specific example names made generic. (lane wall)
- 2.1 (2026-12-10): moved from the generic pack, 2026-12-10.
