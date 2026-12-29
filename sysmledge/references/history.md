# SysMLEdge skill history

- 1.5.8: Variants that share the same parts: the shared def declares boundary ports bound to its inner parts' ports, and external parts connect only to those ports, in the model and on the delta sheet; adds pointers to the full lesson in the playbook chapters `good-model` and `hardware-model`.
- 1.5.7: How much detail adds variants that share the same parts: one abstract shared part def that each variant specialises with `:>`, no duplicated parts or links in per-variant context packages, external parts kept outside the shared def, and one shared sheet plus a delta sheet per variant.
- 1.5.6: What the engine does not check, and the Model chapters done line: each item the engine skips is checked by a rerunnable check, or reported as not run, never passed silently.
- 1.5.5: Backup to your repo step 2: a model-only export PR carries no CHANGELOG line, code PRs keep theirs; the stamp path is `sysml-models/.desk-rev`.
- 1.5.4: Backup to your repo step 2 scopes box CI by what the export PR changes: a model-only export PR (only `sysml-models/` and `.desk-rev`) runs just the model and SysML checks; any PR that changes code, mixed PRs included, runs every workflow job as written.
- 1.5.3: Client install (`inkmiragian`) adds token storage: the file fallback when no usable keychain exists, and when to set `INKMIRAGIAN_KEYCHAIN` to `keychain`, `file` or `off`.
- 1.5.2: adds Client install (`inkmiragian`): run the local client with `npx inkmiragian@latest`, its README commands, and the Datumleaf part (read-only, no login).
- 1.5.1 (2026-12-10): cites the SysMLEdge v0.11.0 release (tag `v0.11.0` at main 6dfb5bc) instead of an unreleased main commit.
- 1.5.0 (2026-12-10): follows SysMLEdge playbook 2.8.0. Adds Model chapters (firmware, software, hardware) and What the engine does not check; says that `validateModel` does not check them; adds the `exportDesk` reply order; names the 2026-12-09.1 reference rule and the 0.45.0 engine pin.
- 1.4.1 (2026-12-09): the archived-pin note no longer names a project.
- 1.4.0 (2026-12-08): adds Writing requirements and follows SysMLEdge `good-model` 2.6.0.
- 1.3.0: adds the How much detail rule (SysMLEdge playbook `good-model`, 2.4.0).
