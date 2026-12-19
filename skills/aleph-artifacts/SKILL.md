---
name: aleph-artifacts
description: Product artifact generator for roadmaps, PRDs, vision docs, changelogs, status reports, and monorepo propagation from Beads (bd 1.1+) and brainstorms; supersedes interpath:artifact-gen (CUJ generation delegates to Cujgel).
---

# Aleph Artifacts — Product Artifact Generator

Generate and refresh product planning artifacts (**roadmap**, **prd**, **vision**, **changelog**, **status**, **monorepo-roadmap**, **propagate**) from live `bd` 1.1+ Dolt trackers, brainstorms, and repository context.

> **CUJ boundary:** Critical User Journey (`cuj`) authoring and visual verification belong to **`Cujgel`** (`cujgel:*`). Only fall back to legacy [cuj.md](../artifact-gen/phases/cuj.md) if `Cujgel` is not installed.

## Path Resolution & Non-Destructive Rules

- Resolve `INTERPATH_ROOT` to `${CLAUDE_PLUGIN_ROOT}` (in Codex, resolve this `SKILL.md` symlink and set `INTERPATH_ROOT` two directories above the resolved **skill directory**). Run helper scripts (`scripts/sync-roadmap-json.sh`, `scripts/roadmap_snapshot.py`, `scripts/render_backlog.py`, `scripts/publish_roadmap.py`) by absolute path while keeping the target project as CWD. If a required script is missing, report the gap rather than installing it mid-run.
- **Explicit override rule:** An explicit user destination, template, or preservation instruction takes precedence over canonical defaults; never overwrite or move unrelated local edits.

## Step 1: Select Artifact Type & Detect Monorepo

- Types: `roadmap`, `prd`, `vision`, `changelog`, `status`, `monorepo-roadmap`, `propagate`. Ask if ambiguous.
- **Monorepo auto-detection:** Upgrade `roadmap` to `monorepo-roadmap` when CWD has a `.beads/` tracker (or `bd` data), does NOT itself have `.claude-plugin/plugin.json` at root, AND has at least one top-level subdirectory whose own subdirectories contain `.claude-plugin/plugin.json` or `CLAUDE.md`.

## Step 2: Shared Discovery (`bd` 1.1+ Dolt)

Run `bd` from the workspace tracker root (never legacy `bd sync` / `bd daemon`). For roadmaps, refresh `docs/roadmap.json` via `scripts/sync-roadmap-json.sh` first when present. Load the matching discovery phase lazily:
- **Single-project (`roadmap`, `prd`, `vision`, `changelog`, `status`):** [discover.md](../artifact-gen/phases/discover.md)
- **Monorepo (`monorepo-roadmap`, `propagate`):** [discover-monorepo.md](../artifact-gen/phases/discover-monorepo.md)

## Step 3: Execute Generation Phase

Load only the phase file matching the requested artifact (plus [source-catalog.md](../artifact-gen/references/source-catalog.md) and [output-templates.md](../artifact-gen/references/output-templates.md) as needed):

| Type | Phase File | Canonical Output Path (Step 4) |
|---|---|---|
| `roadmap` | [roadmap.md](../artifact-gen/phases/roadmap.md) | `docs/${module}-roadmap.md` + `docs/roadmap.json` |
| `prd` | [prd.md](../artifact-gen/phases/prd.md) | `docs/PRD.md` |
| `vision` | [vision.md](../artifact-gen/phases/vision.md) | `docs/${module}-vision.md` |
| `changelog` | [changelog.md](../artifact-gen/phases/changelog.md) | Existing `docs/CHANGELOG.md` or root `CHANGELOG.md` (default: root `CHANGELOG.md`) |
| `status` | [status.md](../artifact-gen/phases/status.md) | `docs/STATUS.md` |
| `monorepo-roadmap` | [roadmap-monorepo.md](../artifact-gen/phases/roadmap-monorepo.md) | Root `docs/${module}-roadmap.md` |
| `propagate` | [roadmap-monorepo.md](../artifact-gen/phases/roadmap-monorepo.md) → [propagate.md](../artifact-gen/phases/propagate.md) | `docs/roadmap.md` in each sub-module |

## Step 4: Output (Canonical Witness)

1. **Always overwrite the canonical path** — never suffix filenames with dates or timestamps (git is the version archive). A brief diff summary is informational, not a confirmation gate.
2. **Orphan dated witnesses:** Only move dated copies (`docs/${module}-{roadmap,vision}-<DATE>.md`) to `docs/.archive/YYYY-MM-DD/` when evidence identifies them as earlier generated copies of the same artifact and cleanup is in scope; never touch hand-curated parallel docs (leave alone and report if uncertain).

## Step 5: Roadmap Bead Consistency Check (Roadmap Only)

After writing `roadmap` or `monorepo-roadmap`:
1. Verify every referenced bead ID exists via `bd show <id>` (`ERROR` if missing).
2. Cross-check `bd list --status=open` for unmentioned open beads (`WARNING`) and verify "recently completed" IDs are closed (`INFO`).
3. If zero errors, print `"Roadmap-bead consistency: all IDs verified."` (or run `scripts/audit-roadmap-beads.sh` if present).

## Legacy Compatibility

Supersedes `interpath:artifact-gen` (kept intact during transition while `/interpath:*` commands migrate).
