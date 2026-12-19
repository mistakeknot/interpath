---
name: aleph-artifacts
description: Product artifact generator for roadmaps, PRDs, vision docs, changelogs, status reports, and monorepo propagation from Beads (bd 1.1+) and brainstorms; supersedes interpath:artifact-gen (CUJ generation delegates to Cujgel).
---

# Aleph Artifacts — Product Artifact Generator

Generate and refresh product planning artifacts (**roadmap**, **prd**, **vision**, **changelog**, **status**, **monorepo-roadmap**, **propagate**) from live `bd` 1.1+ Dolt trackers, brainstorms, and repository context.

> **CUJ boundary:** Critical User Journey (`cuj`) authoring and visual verification belong to **`Cujgel`** (`cujgel:*`). Only fall back to legacy [cuj.md](../artifact-gen/phases/cuj.md) if `Cujgel` is not installed.

## Path Resolution & Non-Destructive Rules

- Resolve `INTERPATH_ROOT` to `${CLAUDE_PLUGIN_ROOT}` (or two directories above this resolved `SKILL.md` symlink in Codex). Run helper scripts (`scripts/roadmap_snapshot.py`, `scripts/render_backlog.py`, `scripts/publish_roadmap.py`) by absolute path while keeping the target project as CWD. If a required script is missing, report the gap rather than installing it mid-run.
- **Preservation rule:** An explicit user destination, template, or preservation instruction takes precedence over defaults. Only archive a dated file when evidence proves it is an earlier generated copy of the same artifact and cleanup is in scope; never overwrite or move unrelated local edits.

## Step 1: Select Artifact Type & Detect Monorepo

- Types: `roadmap`, `prd`, `vision`, `changelog`, `status`, `monorepo-roadmap`, `propagate`. Ask if ambiguous.
- **Monorepo auto-detection:** If the user asks for `roadmap` from a directory that has a `.beads/` tracker (or `bd` data) AND nested subdirectories containing `.claude-plugin/plugin.json` or `CLAUDE.md` — and does NOT itself have `.claude-plugin/plugin.json` at root — route to `monorepo-roadmap`.

## Step 2: Shared Discovery (`bd` 1.1+ Dolt)

Run `bd` commands from the workspace tracker root (never legacy `bd sync` / `bd daemon`). Load the matching discovery phase lazily:
- **Single-project (`roadmap`, `prd`, `vision`, `changelog`, `status`):** [discover.md](../artifact-gen/phases/discover.md)
- **Monorepo (`monorepo-roadmap`, `propagate`):** [discover-monorepo.md](../artifact-gen/phases/discover-monorepo.md)

## Step 3: Execute Generation Phase

Load only the phase file matching the requested artifact (plus [source-catalog.md](../artifact-gen/references/source-catalog.md) and [output-templates.md](../artifact-gen/references/output-templates.md) as needed):

| Artifact | Phase File |
|---|---|
| `roadmap` | [roadmap.md](../artifact-gen/phases/roadmap.md) |
| `prd` | [prd.md](../artifact-gen/phases/prd.md) |
| `vision` | [vision.md](../artifact-gen/phases/vision.md) |
| `changelog` | [changelog.md](../artifact-gen/phases/changelog.md) |
| `status` | [status.md](../artifact-gen/phases/status.md) |
| `monorepo-roadmap` | [roadmap-monorepo.md](../artifact-gen/phases/roadmap-monorepo.md) (template-then-fill) |
| `propagate` | [roadmap-monorepo.md](../artifact-gen/phases/roadmap-monorepo.md) → [propagate.md](../artifact-gen/phases/propagate.md) |

## Legacy Compatibility

Supersedes `interpath:artifact-gen` (kept intact during transition while `/interpath:*` commands migrate).
