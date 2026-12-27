#!/usr/bin/env python3
"""Validate game-agent-skills repository:
1. All 24 skills/*/SKILL.md have valid YAML frontmatter (name == folder, non-empty description).
2. All relative markdown links in README*.md, CONTRIBUTING.md, docs/*.md, and skills/*/SKILL.md exist.
3. No personal/private/lecture tokens or local paths leak into public files.
4. All 46 curated external repos appear in README.md, README.ko.md, docs/SKILLS_CATALOG.en.md, and docs/SKILLS_CATALOG.ko.md.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_PATTERNS = [
    "/Users/",
    "hunsangjo",
    "kekestudio",
    "johunsang@gmail.com",
    "@gmail.com",
    "sobaek",
    "okja",
    "octopusman",
    "keke-game-dev",
    "FAL_KEY",
    "game-development-study",
    "강의",
    "강연",
]

EXPECTED_REPOS = [
    # A. Core shared AI skills (6)
    "emilkowalski/skills",
    "pbakaus/impeccable",
    "petergyang/no-ai-slop",
    "achimala/dream-loop",
    "vercel-labs/agent-desktop",
    "morluto/rea",
    # B. Game / Engine / Video / Cloud AI skills (6)
    "MengTo/Skills",
    "EpicGames/unreal-engine-skills-for-claude-code-plugin",
    "xikhar/pixelcore",
    "heygen-com/hyperframes",
    "cloudflare/skills",
    "ChromeDevTools/chrome-devtools-mcp",
    # C. 3D assets / animation / characters (6)
    "kevintngo/handcraft",
    "na-bey/gait-motion",
    "phongdaot/MocapAnything",
    "vibegameengine/mesh-2-hair",
    "azakhary/humanoit",
    "directed-games/charbaby",
    # D. Web shaders / 3D / physics / motion (14)
    "MengTo/threeui",
    "DavidHDev/canvas-ui",
    "shader-effects-inc/shaders",
    "paper-design/shaders",
    "vercel-labs/vgpu",
    "lucasmarkes/hairline",
    "mrdoob/three.js",
    "pmndrs/react-three-fiber",
    "pmndrs/drei",
    "liabru/matter-js",
    "darkroomengineering/lenis",
    "shuding/cobe",
    "vasturiano/globe.gl",
    "tengbao/vanta",
    # E. Game engines & multiplayer (8)
    "godotengine/godot",
    "bevyengine/bevy",
    "phaserjs/phaser",
    "pixijs/pixijs",
    "BabylonJS/Babylon.js",
    "colyseus/colyseus",
    "excaliburjs/Excalibur",
    "kaplayjs/kaplay",
    # F. Reference-only / excluded (6)
    "gokayfem/conceptual-smooth-rigging",
    "scenario-labs/blender-plugin",
    "MengTo/kage",
    "MengTo/towers",
    "MengTo/sublevel-studio",
    "patch.gg/blendi/motion-lab",
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def parse_frontmatter(path: Path) -> tuple[str | None, str | None]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, None
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, None
    name = None
    desc = None
    for line in lines[1:end_idx]:
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip("\"'")
        elif line.startswith("description:"):
            desc = line.split(":", 1)[1].strip().strip("\"'")
    return name, desc


def main() -> int:
    errors: list[str] = []

    # 1. Validate skills/*/SKILL.md
    skills_dir = ROOT / "skills"
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if len(skill_dirs) != 24:
        errors.append(f"Expected 24 skills under skills/, found {len(skill_dirs)}")
    for sdir in skill_dirs:
        md = sdir / "SKILL.md"
        if not md.is_file():
            errors.append(f"Missing SKILL.md in {sdir.relative_to(ROOT)}")
            continue
        name, desc = parse_frontmatter(md)
        if not name:
            errors.append(f"Missing frontmatter 'name' in {md.relative_to(ROOT)}")
        elif name != sdir.name:
            errors.append(f"Frontmatter name '{name}' != folder '{sdir.name}'")
        if not desc:
            errors.append(f"Missing frontmatter 'description' in {md.relative_to(ROOT)}")

    # 2. Validate relative markdown links
    md_files = (
        list(ROOT.glob("*.md"))
        + list((ROOT / "docs").glob("*.md"))
        + list((ROOT / "skills").glob("*/SKILL.md"))
    )
    for md in sorted(md_files):
        text = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (md.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")

    # 3. Privacy / secret / lecture leak scan
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if ".git" in path.parts or path.name == "validate_skills.py":
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in FORBIDDEN_PATTERNS:
            if pat.lower() in content.lower():
                errors.append(f"Forbidden token '{pat}' in {path.relative_to(ROOT)}")

    # 4. All 46 curated repos across READMEs + both catalogs
    target_docs = [
        "README.md",
        "README.ko.md",
        "docs/SKILLS_CATALOG.en.md",
        "docs/SKILLS_CATALOG.ko.md",
    ]
    for doc in target_docs:
        doc_text = (ROOT / doc).read_text(encoding="utf-8").lower()
        for repo in EXPECTED_REPOS:
            if repo.lower() not in doc_text:
                errors.append(f"Missing repo '{repo}' in {doc}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"VALIDATION PASSED: {len(skill_dirs)} skills, {len(md_files)} markdown files, "
        f"{len(EXPECTED_REPOS)} repos verified across all 4 docs, 0 privacy/lecture leaks."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
