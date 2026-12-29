---
name: merge-is-not-release
description: Use when you own a repo and have just merged a PR, or are about to bump a version, push a tag, publish a GitHub release or upload a package. A merge is not a release; cut one only when the owner asks.
metadata:
  pattern: rule
  version: "1.0.2"
---

# Merge is not a release

**Rule.** A merge is not a release. After a merge, do not open a release or version-bump PR, push a tag, publish a GitHub release, or upload a wheel or other package unless the owner asked for that release, in their own words.

## When the owner does ask

- Cut only the release they named (version, repo, channel). One ask is one release; it does not cover later merges.
- Follow the fixed ship order: merge feature PRs first, then merge the version-bump release PR, then tag and publish, and only then deploy that release commit and reproject desks. Never deploy before the version-bump release commit is tagged and published.
- Follow the repo's own versioning law (for example its ROADMAP or release notes) for the number.
- Report the tag, release link and package version back to whoever asked.
- If the product has a pre-rollout sandbox exam, run it before the rollout and cite the result in the rollout request.

## After a merge, instead

- Report the merge (PR link, commit) and stop.
- If the merged work looks worth shipping, say so in one sentence and let the owner decide. Ask with an option card, never as a prose question.
- Leave release notes, changelog entries for an unreleased section, or a draft release only if the repo's own process says to; never publish them.

## Checklist before any tag, release or upload

1. Did the owner ask for this release, in their own words, in this chain?
2. Is it the version and repo they named?
3. If either answer is no, stop and ask.

## History
- 1.0.1 (2026-12-18): when the owner asks for a release, run the product's pre-rollout sandbox exam if it has one, and cite the result in the rollout request.
- 1.0.2 (2026-12-29): adds the fixed ship order (feature PRs -> version-bump PR -> tag and publish -> deploy that release commit and reproject desks).
