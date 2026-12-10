---
name: sysml-behaviour-generator
description: >-
  Load when writing or extending a behaviour-*.sysml package: state machines (states, transitions, events), actions, and lifecycle patterns such as power-cycle recovery, reconnect, sticky DHCP, multi-edge join, or ordered commissioning.
metadata:
  pattern: generator
  output-format: sysml
  secondary: ask-first (gather inputs before generating)
  version: "1.3"
  pairs_with: [sysml-software, sysml-requirements, sysml-outputs]
token_guardrails: |
  - Ask for missing names/events before generating large state machines.
  - After inserting behaviour: SysML v2 MCP validate; update root imports and config load order if new file.
  - Load references/behaviour-style-guide.md when generating; avoid pasting full OMG examples into chat.
  - Prefer generic patterns (sticky MAC reservation, ordered commissioning, reconnect backoff) -- do not hard-code site IPs in skill stubs.
  - After substantive .sysml changes: sync outputs/diagrams when the user wants operator flows. The coordinator handles MemNet cache updates; builders skip this.
---

# SysML behaviour generator

**When:** User wants a **`behaviour-<project>.sysml`** package or extensions: **state machines**, **events**, transitions, docs; optionally links to **requirements** and **deploy**.

## Pipeline

1. **Ask first** — If missing: **project folder**, **behaviour package name**, **state machine name**, **states**, **events/triggers**, **initial** / **error** states. One short question per gap.

2. **Conventions** — [references/behaviour-style-guide.md](references/behaviour-style-guide.md): file name, load order after `deploy-*`, root imports.

3. **Generate** — [assets/state-machine-stub.sysml](assets/state-machine-stub.sysml):
   - **`attribute def`** per event/signal (with `doc /* ... */`).
   - **`state def`** with `entry; then <initialState>;`, **`state`**, **`transition`** `first` / `accept` / `then`.
   - **`action def`** when the project uses named actions for operator or host sequences.
   - **`doc`** on `state def` and each material state.

4. **Plant / multi-edge patterns (when user asks)** — Prefer reusable patterns (no site-specific addresses in stubs):
   - **Ordered commissioning** — DHCP / sticky reservations → transport ready → switch visibility → inventory table commit.
   - **Sticky DHCP** — reserved MAC keeps IPv4 across reconnect; guest pool for unknown bring-up only; promote guest → reservation.
   - **Power-down / power-up** — link down → renew/rebind → MQTT reconnect (backoff) → resume; inventory rows persist.
   - **Multi-edge join** — per-site bands / role offsets; many edge actors join the same plant LAN and MQTT namespace.
   Cross-link parent requirementIds in **doc**; ask **sysml-requirements** to **refine** / **derive** children when new obligations appear.

5. **Integrate** — Root imports behaviour **after** deploy; **`config.yaml`** entry before root if new file ([sysml-modeling-workflow](../sysml-modeling-workflow/SKILL.md)).

6. **Requirements (optional)** — **`satisfy`** or **doc** refs only when the project already uses that pattern; do not invent requirement IDs without confirmation.

7. **Verify** — **sysml-v2 MCP validate** if connected (else Grep/Read review). **Preview** state diagram only if user asked.

8. **Outputs** — Align behaviour sections and, for commissioning/setup, **`outputs/diagrams/`** plant-setup style flowcharts (**sysml-outputs**).

## Pairing

- **sysml-software** — software parts that host behaviour.
- **sysml-connections** — logical software connections when behaviour drives data flow.
- **sysml-requirements** — refine/derive commissioning or power-cycle children.

**Repo:** [sysml-modeling-workflow](../sysml-modeling-workflow/SKILL.md) · Example: the target project's `behaviour-*.sysml`

## History
- 1.3 (2026-12-09): project-specific example names made generic. (lane wall)
- 1.3 (2026-12-10): moved from the generic pack, 2026-12-10.
