---
name: sysml-reference
description: >-
  Load only when the user explicitly asks for SysML v2 grammar or keyword lookup (EBNF, production
  rules), for how to obtain and use the OMG SysML v2 Release libraries and spec, or for installing and
  calling the sysml-v2 LSP MCP server. Never load automatically during normal modeling turns.
disable-model-invocation: true
metadata:
  pattern: tool-wrapper
  domain: sysml-v2
  version: "2.0"
token_guardrails: |
  - Load the large syntax extract only for the rule you need; do not paste it into chat.
  - Use the sysml-v2 MCP if connected, else Grep/Read. Never treat an MCP workspace URI index as the model SSOT.
---

# SysML v2 reference (on request only)

Three references in one skill. Other sysml-* skills mention the sysml-v2 MCP but do not require this skill.

## Grammar and keywords

- Normative extract: [references/sysml-v2-syntax-reference.md](references/sysml-v2-syntax-reference.md) (large; open the section you need). The full OMG spec is linked at its top.
- Use it when editing or reviewing `.sysml` and you need keywords, EBNF, or production rules, or when a parser or validator diagnostic needs checking against the grammar.
- For *how* to express something (not raw grammar), use the SysML Forum / FAQ step in **sysml-modeling-workflow**.

## OMG SysML v2 Release

- Guide: [references/sysml-v2-release-how-to-use.md](references/sysml-v2-release-how-to-use.md).
- Summary: edit textual `.sysml` in your editor with the sysml-v2 MCP if connected; keep the Release repo on disk for the normative libraries (for example under `sysml-models/libs/omg/SysML-v2-Release/`, or wherever the open repo's `config.yaml` points) and for the spec PDFs and examples.

## sysml-v2 MCP (sysml-v2-lsp)

If a sysml-v2 MCP is connected, use it; otherwise use Grep/Read on the live `.sysml` files and review edits by hand.

1. **Upstream:** [daltskin/sysml-v2-lsp](https://github.com/daltskin/sysml-v2-lsp), npm package `sysml-v2-lsp`. The MCP entry point is `dist/server/mcpServer.js` (or the npm bin `sysml-mcp`). Grammar and parser ship inside `dist/`.
2. **Install:** `npm install --ignore-scripts sysml-v2-lsp` into a tools folder of your choice. (Version 0.23.0 has a POSIX-only `postinstall`, so plain `npx` fails on Windows.)
3. **Register:** add one MCP server named `sysml-v2` in your client's MCP config that runs `node <tools-folder>/node_modules/sysml-v2-lsp/dist/server/mcpServer.js` over stdio. For example in Claude Code: `claude mcp add sysml-v2 -- node <path>/mcpServer.js`. Avoid a duplicate project-level entry.
4. **Tool arguments:** [references/tool-parameters.md](references/tool-parameters.md): `code` (inline SysML text) for validate / parse / preview; `name` for getDefinition, getReferences, getHierarchy. Query the file or code just loaded. If the client's tool descriptor disagrees with a new release, follow the descriptor.
5. **Before preview / visualize / complexity calls:** read [references/mcp-rules.md](references/mcp-rules.md). Agent notes: [references/mcp-policy.md](references/mcp-policy.md).
6. **De facto:** grammar-valid SysML can still misrepresent as-built wiring; cross-check deploy and outputs per [de-facto-modeling.md](../sysml-traceability/references/de-facto-modeling.md).
7. **Version check:** compare your installed version with `npm view sysml-v2-lsp version`; restart the MCP client after upgrades. The bundled `mcpServer.js` is not user source; do not edit it.
