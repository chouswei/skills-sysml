# SysML v2 MCP — tool arguments (daltskin/sysml-v2-lsp)

Verified against the **npm `sysml-v2-lsp`** MCP server (server key `sysml-v2`). Your MCP client shows the live schema in the tool descriptors; if a release differs, follow the descriptor. If the sysml-v2 MCP is not connected, use Grep/Read instead.

## Inline model text: `code`

Pass **full SysML v2 source** as a string in **`code`** for:

| Tool | Typical `code` use |
|------|---------------------|
| **validate** | Required for inline validation (otherwise use whatever `uri`/workspace fields the descriptor allows). |
| **parse** | Same. |
| **getDiagnostics** | Same. |
| **getSymbols** | Same. |
| **getModelSummary** | Same. |
| **preview** | Same; set **`view`** (e.g. `general`, `interconnection`, `state`) per descriptor. |
| **getComplexity** | Same; call **only** when the user asked for complexity/metrics ([mcp-rules.md](mcp-rules.md)). |

If the tool returns **Input validation error** / **`code` expected string**, the model text was omitted or the wrong key was used.

## Symbol / element lookup: `name` (not `symbolName`)

These tools expect the **symbol or element simple name** in **`name`**:

| Tool | `name` meaning |
|------|----------------|
| **getDefinition** | Definition to resolve (e.g. `SamplePart`, `NetgearGS728TPv3`). |
| **getReferences** | Symbol whose references to list (definition or usage name, per server behaviour). |
| **getHierarchy** | Element whose containment chain to return (e.g. a `part` usage name). |

Do **not** use `symbolName`, `elementName`, or `qualifiedName` unless the MCP descriptor for your build explicitly shows them.

## Upstream / install

- Source & releases: [daltskin/sysml-v2-lsp](https://github.com/daltskin/sysml-v2-lsp).
- npm package **`sysml-v2-lsp`**; MCP CLI bin **`sysml-mcp`** (same script as `mcpServer.js`).
- **No** supported `npx sysml-v2-lsp validate` CLI.
- **Windows:** `npm install` may fail in **postinstall**; use **`--ignore-scripts`**.
- In model-based project repos, SysML model files live under `sysml-models/`.

## Noise: `mcpServer.js`

The published **`mcpServer.js`** is a **large minified bundle**. Do not `@`-edit it; follow the troubleshooting guidance in the `sysml-reference` skill.
