# Writing SysML for SysMLEdge (sysmledge 1.3.0)

Part of sysmledge; its SKILL.md rules govern.

How much to put in the model is in the skill's How much detail section (product playbook `good-model`).

The text in `delta_sysml` and `replaceFile`, as main 761085f8 accepts it. The projection parses with the pinned ANTLR grammar (submodule `vendor/sysml-v2-grammar` at 14b0d7a2, v2026.08.1, OMG release 2026-08) and falls back to a regex scan per file on a parse error. `validateModel` uses sysml-v2-lsp 0.39.0; `dryRun` only trial-builds. Sources: playbooks `propose-a-change`, `errors`, `workflow` (topic `guide`), and docs/validation.md. Cite those; do not restate them.

- **Format:** `delta_sysml` (plain SysML v2 text) or `replaceFile` only. GQL writes (`delta_gql`) are not built. `gql` is a bounded read tool (mode `read`, `context`, `impact`); a free GQL statement and the rename to `query` are not shipped.
- **Keywords are not names.** Every lowercase keyword in `vendor/sysml-v2-grammar/grammar/SysMLv2Lexer.g4` is reserved. Common traps: `exit`, `entry`, `end`, `in`, `out`, `inout`, `item`, `port`, `state`, `flow`, `event`, `message`, `type`, `feature`, `member`, `step`, `filter`, `frame`, `view`, `variant`, `first`, `then`, `until`, `when`, `while`, `do`, `send`, `accept`, `return`, `from`, `to`, `via`, `all`, `new`, `ref`, `default`, `derived`, `constant`, `language`, `locale`, `doc`, `comment`. Pick another name (`exitPort`), or quote it (`'exit'`).
- **Imports need visibility.** The grammar now requires `private import ISQ::*;` (or `public`). A bare `import X::*;` is a grammar parse error (grammar commit a489c39, which removed patch Fix 5). Write `private import` unless you mean to re-export.
- **Specialization:** `:>` is subclassification between defs (`part def Car :> Vehicle;`) and subsetting between usages (`part wheel :> parts;`). `:>>` is redefinition (`attribute :>> mass = 1200 [kg];`). `:` is feature typing (`part engine : Engine;`). `::>` is a reference subset (`ref`). Keywords `specializes`, `subsets`, `redefines`, `typed by` and `references` are the same.
- **Reopened packages:** reopening a package in another ship file is allowed. A named direct member declared in two or more files, of any kind, is `cue_conflict|member Q=2` (`MERGE_PREFLIGHT`). Package headers (visibility, short name, alias) must match. Docs and imports may differ. To change an existing member, use `replaceFile`, not a delta. This is a SysMLEdge rule; see docs/validation.md.
- **Units:** type physical quantities with the preloaded ISQ/SI (`attribute mass : ISQ::MassValue = 1200 [SI::kg];`). Never use `String = "TBD"` for one. Preload is ISQ and SI only, and `libs/` is never shipped, so the text must be self-contained under `models/` apart from that preload.
- **No invented keywords** (`implement`, `realize`). Plans use `allocate`, and requirements use `satisfy` (playbook `workflow`).
- **Expressions (grammar 2026.08):** official precedence (`**`/`^` bind tighter than `*` and associate to the right; `if a ? b else c` ends the expression). Trailing commas in `[...]` and `#(...)` are accepted, but empty `a[]` is not.
- **Check before asking for a Save:** `stageDelta` `dryRun` (build), then `validateModel {id}` (checks). Read `validateModel`'s diagnostics; `ambiguous-namespace-name` means a duplicate member.
