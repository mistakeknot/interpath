"""Tests for interpath skill structure."""

from pathlib import Path

import pytest

from helpers import parse_frontmatter


SKILLS_DIR = Path(__file__).resolve().parent.parent.parent / "skills"
SKILL_DIRS = sorted(
    d for d in SKILLS_DIR.iterdir()
    if d.is_dir() and (d / "SKILL.md").exists()
)


def test_skill_count(skills_dir):
    """Total skill count matches expected value."""
    dirs = sorted(
        d for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    )
    assert len(dirs) == 2, (
        f"Expected 2 skills (aleph-artifacts + artifact-gen), found {len(dirs)}: {[d.name for d in dirs]}"
    )


@pytest.mark.parametrize("skill_dir", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_has_frontmatter(skill_dir):
    """Each SKILL.md has valid YAML frontmatter with 'name' and 'description'."""
    fm, _ = parse_frontmatter(skill_dir / "SKILL.md")
    assert fm is not None, f"{skill_dir.name}/SKILL.md has no frontmatter"
    assert "name" in fm, f"{skill_dir.name}/SKILL.md frontmatter missing 'name'"
    assert "description" in fm, f"{skill_dir.name}/SKILL.md frontmatter missing 'description'"


def test_artifact_gen_phases_exist(skills_dir):
    """artifact-gen skill has all expected phase files."""
    phases_dir = skills_dir / "artifact-gen" / "phases"
    expected = [
        "discover.md", "roadmap.md", "prd.md", "vision.md", "changelog.md", "status.md",
        "discover-monorepo.md", "roadmap-monorepo.md", "propagate.md",
    ]
    for name in expected:
        assert (phases_dir / name).exists(), f"Missing phase: {name}"


def test_artifact_gen_references_exist(skills_dir):
    """artifact-gen skill has reference files."""
    refs_dir = skills_dir / "artifact-gen" / "references"
    expected = ["source-catalog.md", "output-templates.md"]
    for name in expected:
        assert (refs_dir / name).exists(), f"Missing reference: {name}"


def test_aleph_artifacts_skill_contract(skills_dir):
    """aleph-artifacts stays under budget, decouples CUJ to Cujgel, and resolves all links."""
    import re

    aa = skills_dir / "aleph-artifacts"
    full = aa / "SKILL.md"
    compact = aa / "SKILL-compact.md"
    full_text = full.read_text(encoding="utf-8")
    compact_text = compact.read_text(encoding="utf-8")
    assert len(full_text.encode("utf-8")) <= 5120
    assert len(compact_text.encode("utf-8")) <= 2048
    for tok in (
        "Cujgel",
        "docs/${module}-roadmap.md",
        "docs/PRD.md",
        "docs/${module}-vision.md",
        "CHANGELOG.md",
        "docs/STATUS.md",
        "Always overwrite the canonical path",
        "Roadmap Bead Consistency Check",
        "bd show <id>",
        "interpath:artifact-gen",
    ):
        assert tok in full_text, f"aleph-artifacts missing {tok!r}"
    assert "Always overwrite the single canonical path" in compact_text
    assert "docs/PRD.md" in compact_text and "docs/STATUS.md" in compact_text
    for p in (full, compact):
        txt = p.read_text(encoding="utf-8")
        assert not re.search(r"/(?:home|Users|root)/[A-Za-z0-9._-]+/", txt)
        for target in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", txt):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            assert (p.parent / target).resolve().is_file(), f"Broken link in {p.name}: {target}"
