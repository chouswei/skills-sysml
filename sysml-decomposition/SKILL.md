---
name: sysml-decomposition
description: >-
  Load when a part def has grown too large (long doc, many attributes, mixed responsibilities) and should be split into nested stage parts with typed inter-stage ports and connections, including multi-stage signal-processing or firmware pipelines.
metadata:
  domain: sysml-v2
  version: "2.1"
---

# SysML nested decomposition

Pick the mode that matches the request:

| Mode | When |
|------|------|
| **Nested structure** | The general method: boundaries, typed ports, nested part defs, connections |
| **Worked example** (signal-processing pipeline) | Multi-stage DSP firmware; see [references/decomposition-worked-examples.md](references/decomposition-worked-examples.md) |

Use the method first; the pipeline section is a worked example of it.

## Mode: Nested structure

Rules:

- Load references/nested-structure-examples.md only when a worked example is needed.
- Keep this turn to one container and its nested stages; do not rewrite unrelated parts.

### When to Use This Skill

Use this skill when:

- **Monolithic part too large** — Part def has >200 lines of doc, many attributes, unclear responsibilities
- **Multiple processing stages** — Acquisition → Processing → Output is natural decomposition
- **Parallel subsystems** — E.g., 4 QPD channels, each with own acquisition + demod pipeline
- **Explicit data flow matters** — You need to trace "data flows from Stage A to Stage B"
- **Reusability** — Each nested stage could be reused elsewhere (e.g., Stage1Def in another project)

**Real-world example:** Decomposing QpdAcquisitionFirmware from 60+ lines of monolithic doc into 4 nested stages with explicit inter-stage ports and connections.

### Quick Pattern

```
ContainerPart (top-level)
├── part stage1 : Stage1Def;
├── part stage2 : Stage2Def;
├── part stage3 : Stage3Def;
└── // connections between stages
    connection link12 : DataFlow { end port source ::> stage1.output; end port sink ::> stage2.input; }
```

### Step 1: Identify Logical Boundaries

Read the monolithic part's doc and attributes. Mark natural stage boundaries.

**Example from QpdAcquisitionFirmware:**

```
Stage 1: SPI Acquisition (52.6 kSa/s)
  Attributes: sampleRateHz, adcBitsPerSample, parallelThreads
  Input: FourChannelPdModule ADC board → Output: Raw 16-bit ADC samples

Stage 2: Lock-In Demodulation (52.6 kSa/s core → 3.2875 kHz)
  Attributes: referenceFrequencyHz, decimationFactor, algorithmCount
  Input: Raw samples → Output: Amplitude, phase, DC offset per channel

Stage 3: Position Calculation (>10 kHz output)
  Attributes: positionUpdateRateHz, confidenceMetric
  Input: Demodulated data (all 4 channels) → Output: x-y position, confidence

Stage 4: Data Aggregation
  Attributes: responseLatencyTargetUs
  Input: Position + demodulated data → Output: Response packet
```

### Step 2: Create Typed Port Definitions

Define ports that **only** carry data needed between stages (avoid generic `SoftwareDataPort` for cross-stage flow).

**Template:**
```sysml
port def StageXToYPort {
  doc /* Data flowing from Stage X to Stage Y */
  out result1 : Type1;
  out result2 : Type2;
}
```

**Naming rule:** `StageName + OutputPort` (e.g., `AcquisitionOutputPort`, `DemodulatedDataPort`).

### Step 3: Define Nested Part Defs

For **each** stage, create a part def with:
- **doc**: clear role, hardware resources, execution model (sync/async, rates, latency)
- **attributes**: stage-specific parameters (rates, decimation, filter cutoffs, etc.)
- **ports**: input/output using typed port defs from Step 2

**Template:**
```sysml
part def Stage2Processing {
  doc /*
    Stage 2: Process data from Stage 1, prepare for Stage 3.
    Role: Apply algorithms A, B, C to transform input.
    Execution: [Interrupt-driven / DMA-based / threaded]
    Synchronization: [Waits for all inputs / Per-sample / Per-batch]
    Latency: <X µs per input
  */
  attribute processingRateHz : FrequencyValue = 3287.5 [SI::Hz];
  attribute algorithmCount : Integer = 3;
  
  port input1_in : PortType;        // from Stage 1
  port output1_out : OutputPortType; // to Stage 3
}
```

**Rationale:** Each stage as formal part enables modular analysis and resource tracing.

### Step 4: Create Top-Level Container

Create a container part that nests all stages and documents the full pipeline.

**Template:**
```sysml
part def PipelineContainer {
  doc /*
    Top-level processing pipeline orchestrating all stages.
    Data flow: [Describe the overall flow]
    Synchronization: [Global sync mechanism, if any]
    Latency budget: <X µs end-to-end
    Stages: (1) Stage1 — Role; (2) Stage2 — Role; (3) Stage3 — Role
  */
  part stage1 : Stage1Processing;
  part stage2 : Stage2Processing;
  part stage3 : Stage3Processing;
  
  attribute systemLatencyTargetUs : Integer = 500;
  port systemOutput : TopLevelOutputPort;
  
  connection link12 : DataFlow {
    end port source ::> stage1.output;
    end port sink ::> stage2.input;
  }
  // ... repeat for other connections
}
```

**Rationale:** Explicit nesting + connections enable end-to-end traceability and latency verification.

### Step 5: Refactor Monolithic Attributes

Move stage-specific attributes from the container to the nested part defs; keep only system-level parameters on the container. Before/after code: [references/decomposition-worked-examples.md](references/decomposition-worked-examples.md).

### Step 6: Enable Traceability Queries

Verify the nested structure supports answering key questions:

- "Who consumes demodulated data?" → Connections show: position calc + aggregation
- "What's the latency from raw sample to position output?" → Sum of per-stage latencies
- "Which stage uses SPI1?" → Acquisition stage attributes + hardware allocation
- "What happens if demod fails?" → Check error paths in thread state machine

Check with the sysml-v2 MCP if connected (`getReferences` on an inter-stage port should return its consumers; `getDefinition` on a stage returns its attributes and ports), else Grep/Read.

### Step 7: Validate Structure

Run sysml-v2 MCP validate if connected (else Grep/Read review):
- [ ] All nested part defs resolve
- [ ] All inter-stage connections have matching port types
- [ ] No circular dependencies
- [ ] All attributes have valid types and default values

### Validation Checklist

- [ ] Identified 3–6 logical stages from monolithic part's documentation
- [ ] Created typed port defs for inter-stage communication (not generic `SoftwareDataPort`)
- [ ] Created nested part def for each stage with role, attributes, input/output ports
- [ ] Created top-level container part that nests all stages
- [ ] Moved stage-specific attributes from container to respective nested parts
- [ ] Added explicit inter-stage connections with `SoftwareDataFlow` or equivalent
- [ ] Documented synchronization and latency budget at container level
- [ ] SysML MCP validation: 0 errors
- [ ] Tested traceability queries (getReferences, getDefinition) in MCP
- [ ] Updated interconnection doc to reference nested structure

### References

See **references/nested-structure-examples.md** for:
- Full stage part def templates with all attributes
- Complete top-level container with nested instances and inter-stage connections
- Before/after refactoring example (60+ line monolithic → 4 nested stages)
- Traceability verification queries (getReferences, getDefinition in SysML MCP)
- Real-world QpdAcquisitionFirmware decomposition

**Next:** Use the signal-processing worked example (above link) for thread states and latency verification, or **[sysml-connections](../sysml-connections/SKILL.md)** to verify inter-stage data flows.

## Worked example: signal-processing pipeline

The full worked example (QpdAcquisitionFirmware before/after tree, and the 7-step multi-stage DSP pipeline with thread states, inter-stage ports, sync points, latency budget and checklist) is in [references/decomposition-worked-examples.md](references/decomposition-worked-examples.md). Load it only when the user's part is a multi-stage processing pipeline.

## History
- 2.1 (2026-12-09): project-specific example names made generic. (lane wall)
- 2.1 (2026-12-10): moved from the generic pack, 2026-12-10.
