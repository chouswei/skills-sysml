# SysML v2 MCP — agent notes

- **validate** on `.sysml` changes; **preview** for diagram checks.
- Pass **`code`** (file contents or merged snippet) to **validate** / **parse** / **getSymbols** when not using a workspace/URI mode; pass **`name`** to **getDefinition** / **getReferences** / **getHierarchy** (see [tool-parameters.md](tool-parameters.md)).
- Where the model lives (repo files or SysMLEdge desk) follows the README rule in **sysml-modeling-workflow**. Pass file contents via `code` or file paths to MCP tools.
- Stock **daltskin** npm exposes `validate`, `parse`, `getDiagnostics`, `getSymbols`, `getDefinition`, `getReferences`, `getHierarchy`, `getModelSummary`, `preview`, `getComplexity`.
