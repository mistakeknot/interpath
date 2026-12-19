---
name: aleph-artifacts
description: Product artifact generator (roadmap, prd, vision, changelog, status, monorepo-roadmap, propagate) from bd 1.1+ and brainstorms; supersedes interpath:artifact-gen.
---

# Aleph Artifacts (Compact)

Generate `roadmap`, `prd`, `vision`, `changelog`, `status`, `monorepo-roadmap`, or `propagate` (delegate `cuj` work to `Cujgel`).

1. **Resolve paths & safety:** Set `INTERPATH_ROOT` (`${CLAUDE_PLUGIN_ROOT}` or 2 dirs above resolved `SKILL.md` symlink), run scripts by absolute path from target CWD, and never clobber explicit destinations or unrelated local edits.
2. **Discover (`bd` 1.1+):** Auto-upgrade `roadmap` at a monorepo root (has `.beads/` + nested plugin dirs, no root `plugin.json`) to `monorepo-roadmap`. Load `../artifact-gen/phases/discover.md` or `discover-monorepo.md`.
3. **Generate:** Load the matching phase in `../artifact-gen/phases/{roadmap,prd,vision,changelog,status,roadmap-monorepo,propagate}.md` (+ `../artifact-gen/references/{source-catalog,output-templates}.md`).

Supersedes `interpath:artifact-gen`.
