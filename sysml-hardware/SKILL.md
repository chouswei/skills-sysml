---
name: sysml-hardware
description: >-
  Load when adding or changing a hardware part def (development board, HAT, module, breakout, custom PCBA) or a physical multi-pin connector port def (GPIO header, mikroBUS, JST) in a project package or the shared hardware_ports.sysml.
metadata:
  domain: sysml-v2
  version: "2.1"
---

# SysML hardware parts and physical ports

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **Hardware part** | New or changed hardware `part def` |
| **Physical port** | New or changed connector `port def` (`connector { protocol { pin } }`) |

Physical port first when a part needs a new connector type.

## Mode: Hardware part

Rules:

- in-house PCBA, IPN, **network.sysml**, **poe_edge_computer.sysml**: sysml-common-library/references/workspace-lib-conventions.md (skill `sysml-common-library`).
- **Existing part or libs/common edit:** Prefer **sysml-part-reviewer** once to classify under-design / well-design / COTS before substantive edits.
- The coordinator handles MemNet cache updates; builders skip this.

0. **Maturity gate** — If the user edits an **existing** `part def` or a **libs/common** hardware part and has not classified maturity, follow **sysml-part-reviewer** first (only **under-design** allows changes without accompanying docs).
1. **Ask first** — If missing: part name, OTS vs custom/in-house, ports (names and HardwarePorts types), attributes (productCategory, partNumber, current draw, form factor) — ask user. One short question per gap. Map **OTS** → usually **COTS** for reviewer handoff; **custom/in-house** → often **well-design** once baselined.
2. Load `references/part-style-guide.md` for naming, OTS vs custom, and port patterns. For COTS with many identical jacks, load [sysml-traceability/references/de-facto-modeling.md](../sysml-traceability/references/de-facto-modeling.md) and choose **physical** vs **role** port naming consistently with sibling parts in the same library file.
3. Load `assets/part-def-template.sysml` for required structure.
4. Ensure port types exist in HardwarePorts (use sysml-hardware for connectors if needed).
5. Fill template; part def must appear; doc, productCategory, partNumber, and ports required.
6. Return **only** the completed SysML part definition (ready to insert into common lib or project) unless user asked for commentary.

### Pairing

- **sysml-part-reviewer** — classify before changing existing or shared parts.
- **sysml-hardware** — connector `port def` before part ports that use them.
- **sysml-software** / **sysml-connections** — flow items and wiring after part shape exists.
- **sysml-outputs** — after **well-design** / **COTS** changes when the project keeps `outputs/*.md`.

### Inputs to gather

- **Part name** (e.g. PolarFireSoCDiscoveryKit, PatSpiI2cBreakoutHat, NucleoH753zi)
- **OTS or custom** — OTS: product name, Mfr part#; custom: descriptive name, partNumber = house part number (lane pack's part-number skill)
- **Ports** — name, HardwarePorts type (PowerIn5VPort, Gpio40PinPort, SpiPort, etc.)
- **Attributes** — productCategory, partNumber, currentDraw*, formFactor, estimatedCostUsd, etc.

### Post-generation

1. Insert into house `sysml-models/libs/common/parts/*.sysml` or project models (project-specific) -- **network gear -> `network.sysml`**; see workspace-lib-conventions.md (skill `sysml-common-library`).
2. Add to config.yaml model_files if new package
3. Add connections in deploy model
4. Validate: sysml-v2 MCP validate if connected (else Grep/Read review)

## Mode: Physical port

Rules:

- **libs/common `hardware_ports.sysml`:** Pinouts from standards/datasheets behave like **COTS**/baselined specs; substantive edits need rationale or **sysml-part-reviewer** + docs.
- **Physical connector defs** are **de facto** pin truth for PCBs and cables; keep aligned with pin maps and deploy. See [sysml-traceability/references/de-facto-modeling.md](../sysml-traceability/references/de-facto-modeling.md).
- The coordinator handles MemNet cache updates; builders skip this.

1. Load `references/port-style-guide.md` for naming, port types, and compatibility rules.
2. Load `assets/port-def-template.sysml` for required structure.
3. If missing: connector name, pinout source (datasheet/schematic/standard), protocol groups with pin assignments — ask user. Look up pinout from standard (e.g. BCM2835 40-pin, mikroBUS v2.0) if not provided.
4. Fill template; every protocol and the connector must appear. Use `redefines` for I2C/UART when connecting via I2cLink/UartLink.
5. Return **only** the completed SysML port definitions (ready to insert into `hardware_ports.sysml`) unless user asked for commentary.

### Inputs to gather

- **Connector name** (e.g. Gpio40Pin, MikroBus, AcquisitionMcuHat)
- **Pinout** — pin number → signal (from datasheet, schematic, or standard)
- **Protocol groups** — which pins belong to power, I2C, SPI, UART, GPIO, etc.

### Post-generation

1. Insert defs into house `sysml-models/libs/common/parts/hardware_ports.sysml`
2. Use in part defs (e.g. `development_boards.sysml`)
3. Add `I2cLink`/`UartLink` in `connections.sysml` if needed
4. Validate: sysml-v2 MCP validate if connected (else Grep/Read review)

### Pairing

- **sysml-part-reviewer** — when changing existing connector defs or impact on shared lib is unclear.
- **sysml-hardware** — parts that reference these port defs.
- **sysml-common-library** — checklist for any `libs/common` edit.

## History
- 2.1 (2026-12-09): project-specific example names made generic. (lane wall)
- 2.1 (2026-12-10): moved from the generic pack, 2026-12-10; tracker, inventory and private-path names made generic for the public pack.
