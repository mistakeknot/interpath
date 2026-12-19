---
name: aleph-artifacts
description: Product artifact generator (roadmap, prd, vision, changelog, status, monorepo-roadmap, propagate) from bd 1.1+ and brainstorms; supersedes interpath:artifact-gen.
---

# Aleph Artifacts (Compact)

Generate `roadmap`, `prd`, `vision`, `changelog`, `status`, `monorepo-roadmap`, or `propagate` (delegate `cuj` to `Cujgel`).

1. **Resolve paths:** Set `INTERPATH_ROOT` (`${CLAUDE_PLUGIN_ROOT}` or 2 dirs above resolved skill directory); run `scripts/sync-roadmap-json.sh` before roadmaps when present.
2. **Discover (`bd` 1.1+):** Auto-upgrade `roadmap` to `monorepo-roadmap` when CWD has `.beads/`, no root `plugin.json`, and a top-level subdir whose subdirs have `plugin.json` or `CLAUDE.md`. Load `../artifact-gen/phases/discover*.md`.
3. **Generate & Step 4 Canonical Witness:** Load matching phase (`../artifact-gen/phases/*.md`). **Always overwrite the single canonical path** (`docs/${module}-roadmap.md`, `docs/PRD.md`, `docs/${module}-vision.md`, `CHANGELOG.md`, `docs/STATUS.md`) — never write dated copies; explicit user destinations override defaults.
4. **Step 5 Roadmap Check:** Verify all roadmap bead IDs via `bd show <id>` and cross-check `bd list --status=open`.

Supersedes `interpath:artifact-gen`.
