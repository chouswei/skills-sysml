# Workspace conventions: in-house PCBAs, parts, composites

Canonical detail for this repo. Linked from **sysml-common-library** and **sysml-hardware**.

## Part numbers

- **Off-the-shelf parts:** `partNumber` = manufacturer part number; keep the manufacturer with it.
- **In-house parts (self-made PCBAs):** the house part-number scheme (how `partNumber` and any inventory id are formed, and what the part `doc` must state) belongs to the lane pack's part-number skill. Load that skill before setting `partNumber` on an in-house part. Do not invent numbers.
- Keep the board netlist in the open repo's hardware folder and reference it in the part `doc`.

**Refs:** `semiconductors.sysml` (in the open repo) · the open repo's board reference doc · `pcba-workflow`

## New network / switch parts

Add to `sysml-models/libs/common/parts/network.sysml`. Use existing port types from HardwarePorts (`FromCoreRouterPort`, `ToPoeEdgeAIPort`, `UplinkPort`, `NetworkPort`, etc.). Include `attribute productCategory : String` and `doc /* ... */` with brief description and refs. PoE-capable switches: add `poeBudgetTotal`, `poePlusPortCount`, `poePlusPlusPortCount` where applicable.

## New edge composites

Add to `sysml-models/libs/common/composites/poe_edge_computer.sysml` in the right package (`PoeEdgeComputer` or `EdgeAI`). Reuse SharedConnections (`PowerExpansionToRpi5`, `GpioStackPiToExpansion`, `GpioStackExpansionToBreakout`, `PcieLinkRpi5ToM2Hat`, etc.). List parts (`rpi5`, `powerBoard`, `pcieEthM2Hat`, `signalBreakoutHat`, etc.) and connections with `end port ... ::> part.port`. Update the file header comment to mention the new composite.
