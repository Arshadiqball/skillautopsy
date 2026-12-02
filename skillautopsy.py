"""skillautopsy — disable a skill and write an autopsy when its check fails."""
from __future__ import annotations

from pathlib import Path


def install(root: Path, name: str, body: str) -> Path:
    if not name.strip() or not body.strip():
        raise ValueError("name and body required")
    path = root / "skills" / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body.strip() + "\n", encoding="utf-8")
    return path


def run_skill(root: Path, name: str, check_ok: bool, note: str) -> str:
    skill = root / "skills" / f"{name}.md"
    disabled = root / "disabled" / f"{name}.md"
    if disabled.exists():
        raise RuntimeError("skill disabled")
    if not skill.exists():
        raise FileNotFoundError(name)
    if check_ok:
        return "ok"
    if not note.strip():
        raise ValueError("autopsy note required")
    disabled.parent.mkdir(parents=True, exist_ok=True)
    (root / "autopsy").mkdir(parents=True, exist_ok=True)
    disabled.write_text(skill.read_text(encoding="utf-8"), encoding="utf-8")
    (root / "autopsy" / f"{name}.md").write_text(note.strip() + "\n", encoding="utf-8")
    skill.unlink()
    return "disabled"


def repair(root: Path, name: str, new_body: str) -> Path:
    if not new_body.strip():
        raise ValueError("new body required")
    autopsy = root / "autopsy" / f"{name}.md"
    disabled = root / "disabled" / f"{name}.md"
    if not autopsy.exists() or not disabled.exists():
        raise FileNotFoundError("autopsy required")
    path = install(root, name, new_body)
    disabled.unlink()
    return path
