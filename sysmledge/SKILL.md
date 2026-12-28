---
name: sysmledge
description: >-
  Use for SysML v2 desk, model or MCP work on the SysMLEdge product face: which
  MCP to call (the face rule), bind and read a desk, scaffold a new house tree
  under sysml-models/, stage (stageEdit / stageDelta), dryRun, validateModel,
  human-gated Save (saveDesk), STALE and reproject, backup export, lanes, how much detail to model, which playbook chapter to read for firmware, software or hardware models, what the engine does not check, and writing SysML that SysMLEdge accepts. Product skill
  (SysMLEdge).
metadata:
  pattern: pipeline
  version: 1.5.8
---
# SysMLEdge (v1.5.8)

1.5.3: Client install (inkmiragian) adds token storage: the file fallback when no usable keychain exists, and when to set `INKMIRAGIAN_KEYCHAIN` to `keychain`, `file` or `off`.

1.5.2: adds Client install (inkmiragian): run the local client with `npx inkmiragian@latest`, its README commands, and the Datumleaf part (read-only, no login).

1.3.0 adds the How much detail rule (SysMLEdge playbook `good-model`, 2.4.0).

1.5.1 (2026-12-10): cites the SysMLEdge v0.11.0 release (tag `v0.11.0` at main 6dfb5bc, on the releases page of https://github.com/<github-owner>/SysMLEdge) instead of an unreleased main commit.

1.5.0 (2026-12-10): follows SysMLEdge playbook 2.8.0. Adds Model chapters (firmware, software, hardware) and What the engine does not check; says that `validateModel` does not check them; adds the exportDesk reply order; names the 2026-12-09.1 reference rule and the 0.45.0 engine pin.

1.4.1 (2026-12-09): the archived-pin note no longer names a project.
1.4.0 (2026-12-08) adds Writing requirements and follows SysMLEdge good-model 2.6.0.


**Truth:** the repo's `playbooks/` (also through `guide`), `docs/`, and `src/mcp/tool-descriptions.ts`, at https://github.com/<github-owner>/SysMLEdge. Its `AGENTS.md` is the product contract for tool behaviour; where this skill and AGENTS.md differ on tool behaviour, AGENTS.md wins and the difference is a skill bug. The source-of-truth frame below follows the owner.

| Signal | Section |
|--------|---------|
| Which MCP answers product questions | Face rule |
| Desk or repo: which is the truth | Source of truth (per repo) |
| Bind, read, or STALE on an existing desk | Bind and read |
| Who may use the desk, and who may Save | Desk access |
| New house tree under `sysml-models/` | Blank project; references/new-project.md |
| Change the model | Change loop; How much detail; references/writing-sysml.md |
| Model firmware, software or hardware, or generate from a model | Model chapters; What the engine does not check |
| After a Save: STALE, reproject, backup export | Reproject; Backup to your repo |

## Face rule (stated once)
**Face:** the product MCP `sysmledge` (streamable HTTP, Bearer, TLS). A MemNet tip MCP is engine plumbing and never answers product questions. MemNet is never exposed on a public face. An archived project's pin is refused by every desk tool.

| MCP | Role | Product asks? |
|-----|------|---------------|
| **sysmledge** | Product face, host of `model@rev` | YES: reads, stage, Save, bind, unbind, STALE |
| **MemNet tip** (`memnet-pi`) | Engine plumbing under the host, private (Pi/LAN) | NO. Ops only: tip serve bounce, `session_not_found`, empty tip `pin_map` |

If anyone asks "which MCP?", the answer is `sysmledge`. Tip calls count as 0. Never route product traffic to the tip, and a tip hydrate or ship path stays off unless an ops owner enables it.

**Tools:** use the live `tools/list` (or `guide` with no topic) as the tool list. Do not rely on a pinned list; tool names change (for example `gql` may be renamed). Written against SysMLEdge v0.6.0 (desk-access rule matches playbook 1.14.0); the Model chapters, engine and export notes were read at SysMLEdge release v0.11.0 (tag at main 6dfb5bc, playbook 2.8.0). **stage** = `stageEdit` for typed edits, `stageDelta` for `delta_sysml` / `replaceFile` / `retireFiles`; **Save** = `saveDesk {ids:[<id>], confirmHumanSave:true}`. `propose` and `mergeProposal` are deprecated old names; don't use them in new work.

## Source of truth (per repo)
the source of truth depends on the repo. Each repo declares its mode in its own repo skills (`CLAUDE.md` / `AGENTS.md`). Read that declaration before you plan or stage a change.
- **Repo-SSOT mode.** The owning repo's SysML (house path `sysml-models/`) is canonical. The desk on SysMLEdge hosts `model@rev` as the bound working projection of that SysML at a rev; MemNet is the projection engine under the host and holds derived snapshots only.
- **SysMLEdge mode.** The SysMLEdge hosted graph is the working truth; the repo's SysML is the backup, kept by the export PR. AGENTS.md lock (g) (after upload, the SaaS runtime working SSOT is the graph and SysML is the machine-kept mirror @ rev) applies only to repos in this mode, never globally.
- **No mode declared.** Ask the owner with an option card; don't guess.
- **Both modes.** Agents stage; only a human-gated Save (see Change loop step 4) changes the desk; the backup export PR (desk into `sysml-models/`, see "Backup to your repo") brings the repo level. Between a desk Save and its export PR merge, the repo lags the desk: say so when you cite either. Do not keep a second editable copy, and never silently overwrite `sysml-models/` as an agent.

## Invariants

| Rule | |
|------|--|
| Host | product MCP **`sysmledge`**, not tip MemNet |
| Identity | `projectId` + `rev.sha`; reads return `rev.stale` |
| Ship | `models/` (or legacy flat) + top-level `applied/*.sysml`; not `proposals/` or `libs/` |
| Agents | stage only; ask for a Save permit; a human's own yes → `saveDesk` |
| Honesty | after a Save, other sessions STALE until they `reproject` |
| Broken ship | `graph.ok` false stays bound and readable; repair through stage → Save |
| Graph | no graph DB other than the face; MemNet is the engine, never public |
| Humans | work through bots in chat; no ops CLI / ssh |

## Desk access
A SysMLEdge desk is the working desk for the repo's SysML. Repo access carries over to that desk through the ticket in the repo (`.sysmledge/desk-access.json`), so anyone who can access the repo can access the same desk. The creator is the owner of the desk. A ticket is pinned to its one desk; a ticket holder can access that one desk only.

A ticket holder may read, open and close (`openProject` / `closeProject`), stage (`stageEdit`), propose and withdraw (`stageDelta` / `withdrawProposal`), reproject, export (`exportDesk`), and Save its own desk (`saveDesk`, only on the human's own yes with `confirmHumanSave`; `HUMAN_GATE` without it). A ticket never Saves another desk. Save is also open to the owner and to an editor who joined by account or invite key. A viewer gets `ROLE_DENIED`.

Owner-only: `rotateDeskTicket`, `deleteDesk`, `mergeProposal`, `undoSave`, and the other admin actions (`createBlankDesk`, `stageDesk`, `restoreDesk`, `archiveDesk`, and tools that list other desks).

Do not call `rotateDeskTicket` unless the ticket leaked or was exposed, or the owner explicitly asked for a rotation or a revoke. Rotating cuts off everyone who has the repo. When unsure, ask the owner and do not rotate. The reply names the ticket id and the file path, never the ticket text. Do not print a ticket value.

## Bind and read
1. Existing desk: get a chat yes, then call `openProject` with `confirmHumanOpen` true. For a new project, use `createBlankDesk` (`projectId` only) and then `openProject`. If your client opens a new session for each call, pass `projectId` on every call.
2. `rev_status` first. Cite `projectId`, `rev.sha`, `rev.stale` and `graph.ok`.
3. Read with `ask`, `gql` (read, context or impact), `pin_map`, `validateModel`, `presentSystem` (one level at a time; drill down by focus) and `preview {id}` (a change card for a proposal). If the desk is STALE, reads need `staleOk` true. `GIT_UNAVAILABLE` means unknown, not fresh.
4. `SESSION_GONE`: follow the playbook (`guide` topic `stale` / `errors`), which says to reproject or open again after a chat permit.
5. **One turn for independent reads**. Desk reads that don't need each other's results (`rev_status`, `ask`, `gql`, `pin_map`, `guide`) go in ONE turn as parallel tool calls, not one per turn. `validateModel` takes about 15 s a call: run it once per proposal, never as a routine check.

## Blank project
1. Ask first (or go if the human already asked for a new project): `createBlankDesk` with `projectId` only. It never clones. Free tier: 3 projects; a fourth is `TIER_PROJECTS`.
2. After a chat yes, `openProject` with the returned `projectRoot` and `confirmHumanOpen` true. An empty graph is fine. Then `rev_status`.
3. Import existing SysML through `stageDelta` (`delta_sysml` or `replaceFile`), then a human-gated `saveDesk`. Never `stageDesk` with a git URL (always refused).
To scaffold the house tree itself, follow references/new-project.md.

## Change loop (stage, then a human-gated Save)

```
rev_status → stageEdit / stageDelta (dryRun) → validateModel {id} → review → recheck on current rev → human's yes → saveDesk → backup export (your own git)
```

1. `rev_status` on the current rev. Stop if `rev.stale` is not false. `graph.ok` false means the desk ship does not build (hint names the `cue_conflict`), but the desk is still bound and readable and you can still repair it through stage and Save.
2. Typed edit: `stageEdit`. Plain change: `stageDelta` with `delta_sysml` (it saves as `applied/<id>.sysml`). Whole-file replace (the permanent text-import route): `stageDelta` with `replaceFile` (only `models/…` or top-level `applied/*.sysml`) plus `expectedFileSha`, taken from `rev_status` `files[]`. A stale sha is refused, so read it again.
3. `stageDelta` (or `stageEdit`) with `dryRun` true trial-builds the change and writes nothing. It runs **no** model check: `wouldSave` true means the ship builds, not that it validates. Run `validateModel` with the proposal `id` once for that proposal (about 15 s). It runs the pinned engine's name and lint checks only; a clean result does not cover the items in What the engine does not check, so do those by hand. Neither is a Save permit. Skipped validation is not a pass. The validation Save gate exists but is off.
4. Ask for a Save permit in chat. Save needs a human's own yes in this chat from someone who may Save on this desk: the owner, an editor who joined by account or invite key, or a ticket holder (`repo_ticket` editor) on its own desk. A viewer gets `ROLE_DENIED`. A relayed or quoted yes never counts. Then `saveDesk {ids:[<id>], confirmHumanSave:true}`. `saveDesk` with `ids:[]` refuses `SAVE_EMPTY` unless a pending `.sysmledge/desk-access.json` is the only thing to commit; for a model change, pass the staged ids.
The text rules for `delta_sysml` and `replaceFile` are in references/writing-sysml.md. How much to put in the model is in How much detail, which follows the product playbook `good-model`.

## How much detail
Advice from the product playbook `good-model` (section 3, playbook 2.6.0), not a product rule. Too much detail wastes tokens. Too little lets an agent guess, and the design drifts.

- Model every decision; leave out what can be derived. If two engineers could choose differently (an interface, a limit, a mode, or which requirement wins), put it in the model, or an agent guesses. If any competent coder would write it the same way (loops, getters, message wording, file layout inside one module), leave it out: it only costs tokens.
- Put detail where a wrong guess hurts: interfaces, constraints and requirements in full. Inside a part, write only what it has to guarantee.
- An agent should read a slice, not the whole model: the part def, its ports, and the requirements traced to it. `satisfy` and `verify` links make that slice possible.
- Reuse raises the level. A def used many times earns detail; a one-off can stay rough.
- Drift tunes the level. When generated code gets something wrong, add exactly that fact to the model. A modelled fact the code never uses is a candidate to cut.

By kind:

- Hardware and circuits: values, units, tolerances, ratings and pin-level interfaces in full. Internal topology stays a sketch unless the agent is choosing parts.
- Firmware: states, timing, register or protocol contracts and failure modes in full. Code structure stays out.
- Software and services: APIs, data types, error cases and who calls whom. Algorithms stay out unless the algorithm is the requirement.
- Physics and calculations: equations, assumptions and valid ranges, as `calc def` and `constraint def`.
- Mechanical parts: envelope, mounting, interfaces, and thermal or load limits. Geometry stays in CAD.
- Requirements: always a measurable condition and a trace, in every domain.

Variants that share the same parts:

- When variants share the same parts, model the shared parts once in an abstract part def, and have each variant specialise it with `:>`, adding only its own extras.
- Do not duplicate identical parts or links in per-variant context packages; move them into the shared def.
- The shared def declares its boundary ports (for example a data uplink or utilities in), each bound to the matching inner part's port. Keep external parts (for example a plant network switch) outside the shared def, and connect them from the context only to those boundary ports, never to a nested port inside the def.
- Draw one sheet for the shared def plus a small delta sheet per variant that shows only what it adds, with externals outside the boundary and each line ending at a boundary port, rather than drawing each variant flat.
- Full lesson: playbook `good-model` section 6 "Definitions and usages"; short pointers in `good-model` section 3 "How much detail" and `hardware-model` section 6 "Part identity, variants and revisions".

## Model chapters
Read the chapter by slug (`guide` topic) before you model or generate; do not copy it into the model or the brief.

| When | Chapter (order) |
|------|-----------------|
| Modelling firmware or a software service: interfaces, layouts, units, states, timing, failure modes, operations | `software-firmware-model` (37) |
| Code will be written from the model, or you record build state, verification, decisions or code trace | `model-as-compiler-input` (38) |
| Modelling hardware: parts, pins, ratings, budgets, variants, open decisions, a test rig | `hardware-model` (39) |

Hardware, in order (from `hardware-model`; advice, not a server rule):
1. **Classify the part first.** `Maturity { specified; designed; built }` is a typed attribute on the part def. There is no unset literal: unknown means leave it unset, then stop and name the part. `built` needs a revision and a source, and never means verified; a `verification def` does that.
2. **Rig role** `RigRole { deviceUnderTest; emulated }` goes on the usage inside a rig configuration, never on the def. An `emulated` part needs an s-domain plant model.
3. **Source and Open are metadata** (`@Source`, `@Open`). Reuse `partNumber` for identity. A sub-board may differ from its parent; the weakest maturity wins for generation.
4. **Every value has a source or stays unset.** A fact that sits only in `doc` text is not in the model.

Firmware and software: its rules are in the two chapters above. Time units are `s`, `min`, `h` and `d` only; `ms` and `us` need a house units package declared once.

Done when: you named the chapter you followed, and its "Review before you generate" list is checked by a rerunnable check, or each item not checked is reported as not run.

## What the engine does not check
The pinned engine (`sysml-v2-lsp` 0.45.0, behind `validateModel`) does not check: a unit of the wrong dimension or an unknown unit; value ranges; budgets and ratings; duplicate pins or reference designators; a quantity that exists only in `doc` text; or hardware-in-the-loop stability and sample rate. The SE-HW and SE-MCI checks for these are planned, with build state unset. Never say `validateModel` catches them, and never report one of them as checked because `validateModel` was clean. Check each item with a rerunnable check (a script or query over the model at the proposal's rev) and keep its printed output. An item with no such check is reported as not run, never as passed.

## Reproject
AGENTS.md is the contract; in plain words:
- One chat permit is Save plus this-session reproject (default). `saveDesk` defaults `reproject` to true (it queues this session's rebuild; see `rev_status.rebuild`): this session's `rev.sha` moves to the new commit and STALE clears here.
- Escape: `saveDesk(reproject=false)` leaves this session STALE until the agent calls human-gated `reproject` (`confirmHumanReproject=true`) after another chat permit.
- Other open sessions stay on their old `rev.sha` and STALE-refuse until their own reproject, which is human-gated too. Never auto-reproject without that chat permit; never set `confirmHumanReproject` on your own.
- STALE is the sync alarm, not a file-watcher.
- A graph built by an older builder version reads STALE with `staleReasons` including `builder_version` (the current builder is 2026-12-09.1); reproject after a chat yes.
- Automatic reproject refreshes only the merging session. Whether the live deploy matches these defaults is UNKNOWN until verified on a real merge; report what `rev_status` shows.

## Save client timeout (saveDesk / mergeProposal)
A client timeout does not mean the Save failed (seen twice 2026-10-25: timeout, yet the save landed).
1. Do not resend at once. Call `rev_status {detail:"full"}` and check `appliedProposals` for the id, and `rev.sha`.
2. Applied: it is saved. Do not Save again.
3. If `rev_status` shows the view stale (`rev.stale` true), `reproject` needs a human's own yes in chat first. Under Claude: write a blocker row asking for that yes and stop. Never set `confirmHumanReproject` on your own. After the yes, `reproject` once, then `rev_status` again before anything else.
4. Not applied and rev unchanged: resend `saveDesk` once with the same ids and the same permit (the deprecated `mergeProposal` also takes an `idempotencyKey`). A second timeout: stop and write a blocker (time, desk, proposal id, rev before/after).

## Work rules
- **Recheck before the go:** no tool opens an old revision. Right before the go, run `rev_status` and a `stageDelta` `dryRun` on the current rev.
- **Own words:** a go counts only when the person who may give it says it to the agent that acts (Change loop step 4).
- **Backup:** after a desk Save, export the desk into the repo's `sysml-models/` through a PR that the owner merges (see "Backup to your repo").
- **Lanes:** every desk has one desk owner. A platform bot builds the product and does not tend desks. A platform bot never edits or repairs another desk owner's desk: a desk defect goes to its desk owner, and a product defect becomes a SysMLEdge bug.
- **Fallback agent:** read tools only (`rev_status`, `ask`, `gql`, `pin_map`, `validateModel`, `presentSystem`, `preview`, `guide`). It never stages, Saves or reprojects.
- **Humans work through bots.** Never ask a human to run ops CLI or ssh.

## Writing requirements
From the product playbook `good-model` 2.6.0 (repo path `playbooks/good-model.md`, section 7, with a worked example). Sources: OMG SysML v2 7.21 and 7.24; INCOSE Writing Requirements C5, R19, R30.

- One claim per requirement. "and", "or" or "unless" in the text means split it into nested subrequirements.
- Declare a `subject` on every requirement; a nested one shares its parent's.
- Shall text in `doc`, the reason in a second `doc` line, never inside the shall text. Conditions go in `assume constraint`, obligations in `require constraint`.
- Verification is a `verification def` with `objective { verify X; }` and `metadata VerificationMethod` (`inspect`, `analyze`, `demo` or `test`), planned when the requirement is written. A check is never written as a requirement.
- `satisfy` is a design claim that still needs a verify. It never means built; leave build state unset until there is evidence.
- Prefer `:>` or nesting over `#derivation`. State boilerplate once in one requirement and cite it; never repeat it.
- House IDs stay in `attribute requirementId`, not a short name `<'R-1'>`. This departs from the spec on purpose, because the product reads that attribute.

## Backup to your repo (0.6.0)
The face never pushes or fetches.
1. `exportDesk`, then decode `zipBase64` and unzip at the clone root (entries are `sysml-models/…`), replacing `sysml-models/`. The zip also carries unmerged `sysml-models/proposals/`, which are not the model, so keep or drop them per the repo's rule. The zip does not carry `.sysmledge/desk-access.json`.
   The reply puts the small fields first (`projectId`, `rev.sha`, `rev.stale`, `sha256`, `zipBytes`, `base64Chars`), then `files`, with `zipBase64` last. It has no `implementProgress`; read that from `rev_status`. A client that shows only a head and a tail of a large reply can read `zipBytes` and `sha256` from the head. Then read the full-text file it points to, decode `zipBase64`, and check the decoded length against `zipBytes` and the zip's sha256 against `sha256`.
2. Commit, push and open a PR with your own git login; the owner merges it.
   Box CI is scoped by what the PR changes. Check first: if `git diff --name-only <base>...<head>` lists only paths under `sysml-models/` (the stamp is `sysml-models/.desk-rev`), the PR is a model-only export PR, and box CI runs just the model and SysML checks (tests that read `sysml-models/`, `test_sysml_*`, SSOT-to-code tests and the like). If it lists any other path, the PR is a code PR (a mixed PR counts as a code PR), and it runs every `.github/workflows` job as written.
   A model-only export PR carries no CHANGELOG line; code PRs keep theirs.
3. Repo → desk has no pull: stage each changed file with `stageDelta {replaceFile, expectedFileSha}` (sha from `rev_status {detail:"full"}` `files[]`), then `saveDesk`. `reproject {pull}` refuses `PULL_REMOVED`; `stageDesk` with a git URL is refused. A desk git remote is designed (desk-as-git-remote.md, U1) but **not built**; don't promise a URL.

## Client install (inkmiragian)
Use when a repo needs the local inkmiragian client: an MCP server over stdio plus a thin CLI that links the repo to the online desks (SysMLEdge, and Datumleaf read-only).
1. Run it with `npx inkmiragian@latest <command>`. `inkmiragian --help`, `-h` and `help [command]` print usage on stdout and exit 0.
2. Commands (README on main):
   - `inkmiragian mcp`: MCP server over stdio; agent config `{"command": "inkmiragian", "args": ["mcp"]}`.
   - `inkmiragian auth login` (device sign-in), `auth login --with-token --desk sysmledge --face https://<face> [--project <id>]` (desk key on stdin), `auth logout | status | switch | refresh`.
   - `inkmiragian desk list | status|diff <desk> <file> | pull <desk> [files...|--all] [--dry-run] | call <desk> <tool> [argsJson]`.
   - `inkmiragian stamp verify [files...]`: local only, no key, no network.
3. Datumleaf part: `inkmiragian desk call datumleaf <read tool>`, for example `inkmiragian desk call datumleaf cite '{...}'`. It needs no login and sends no credential. Only its 9 public read tools are relayed; `prepare_write`, `submit_write` and unknown tools refuse `notReadOnly`. `desk status|diff|pull` on it refuse (`emptyExport`) and write nothing.
4. Token storage: `auth login` keeps the token in the OS keychain. With no usable keychain, it falls back to a 0600 file under a 0700 folder and prints one notice on stderr; that notice is expected, not an error. Set `INKMIRAGIAN_KEYCHAIN` only to change this:
   - unset or `auto`: keychain when usable, otherwise the file (default).
   - `keychain`: keychain only; with no usable keychain the login refuses with `noKeychain`. Use it where a token must never land in a file.
   - `file` or `off`: always the file, with no notice. Use it when the fallback is intended and the notice is unwanted.
   Datumleaf reads need no login and no token, so they work with no keychain.

Checks: `npx inkmiragian@latest --help` exits 0 and lists `datumleaf` as public and read-only; `desk pull` writes only on a new `desk-pull/<rev>` branch plus a PR, and the owner merges; never print a token or a desk ticket.

## Coordinator with workers and movement limits
1. Put `sysmledge` and `projectId@rev.sha` in every worker prompt; workers pass `projectId` on every call and use product tools only.
2. Each desk has one desk owner; do not send workers to a desk the coordinator does not keep.
3. Staging (or `dryRun`) is not a Save; a human's own yes gives the Save permit.
4. Bind once per desk and keep the bind across movements; don't rebind per task.
5. Cap `gql` and `pin_map` at `maxRows` 150; keep replies under 16 KiB (narrow the query instead of raising the cap).
6. Batch a movement's model changes into ONE proposal; a human's own yes Saves it.
7. Only the movement coordinator calls the desk; helpers get model facts in their task text.
When a shared coordination board is used, keep design text on the desk and only pointers on the board.

## Change card: required "Removed / changed decisions" section
Every change card lists each TBD removed and each decision line deleted or changed, with before and after text and the element it sits on. Write "none" when there are none; never leave the section out.

## Soft-pass kills
tip-as-host · tip-as-face · MemNet on a public face · tunnel localhost as the face · file-watch sync · never-STALE face · agent SSOT write · silent agent Save · a graph DB other than the face · GQL writes before `delta_gql` ships · repairing another desk owner's desk · reusing another desk's session or bind · asking a human for ops CLI or ssh · desk-as-SSOT in a repo-SSOT-mode repo · lock (g) applied globally · guessing a repo's mode · `rotateDeskTicket` without a leak or the owner's explicit ask

## Done when
Report the face, `projectId`, `rev.sha`, `rev.stale`, `graph.ok` and the tools you used, with zero tip calls.

## History
- 1.5.8: Variants that share the same parts: the shared def declares boundary ports bound to its inner parts' ports, and external parts connect only to those ports, in the model and on the delta sheet; adds pointers to the full lesson in the playbook chapters `good-model` and `hardware-model`.
- 1.5.7: How much detail adds variants that share the same parts: one abstract shared part def that each variant specialises with `:>`, no duplicated parts or links in per-variant context packages, external parts kept outside the shared def, and one shared sheet plus a delta sheet per variant.
- 1.5.4: Backup to your repo step 2 scopes box CI by what the export PR changes: a model-only export PR (only `sysml-models/` and `.desk-rev`) runs just the model and SysML checks; any PR that changes code, mixed PRs included, runs every workflow job as written (owner rule 2026-12-22).
- 1.5.6: What the engine does not check, and the Model chapters done line: each item the engine skips is checked by a rerunnable check, or reported as not run, never passed silently (owner card t587s2790).
- 1.5.5: Backup to your repo step 2: a model-only export PR carries no CHANGELOG line, code PRs keep theirs; the stamp path is `sysml-models/.desk-rev` (owner rule 2026-12-22).
