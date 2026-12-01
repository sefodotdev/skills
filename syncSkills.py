#!/usr/bin/env python3
"""Install or update every skill in this repository for local AI tools.

Run with:

    python3 syncSkills.py

A skill is any non-hidden directory below this file that contains SKILL.md.
The directory name is used as the installed skill name.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


REPOSITORY_ROOT = Path(__file__).resolve().parent

# These are the local skill locations used by the AI tools installed on this
# machine. A missing parent application is skipped, while the two shared/Codex
# locations are always created.
DEFAULT_TARGETS = (
    Path("~/.agents/skills"),
    Path("~/.codex/skills"),
    Path("~/.claude/skills"),
    Path("~/.cursor/skills"),
    Path("~/.config/opencode/skills"),
    Path("~/.gemini/antigravity-cli/skills"),
)
ALWAYS_CREATE_TARGETS = {
    Path("~/.agents/skills").expanduser(),
    Path("~/.codex/skills").expanduser(),
}

IGNORED_DIRECTORY_NAMES = {".git", "__pycache__", ".pytest_cache", ".mypy_cache"}
IGNORED_FILE_NAMES = {".DS_Store"}
IGNORED_FILE_SUFFIXES = {".pyc", ".pyo"}


@dataclass(frozen=True)
class SyncResult:
    target: Path
    skill: str
    action: str


def is_hidden_relative_path(path: Path, root: Path) -> bool:
    """Return True when a path has a hidden component below root."""
    return any(part.startswith(".") for part in path.relative_to(root).parts)


def discover_bundles(root: Path) -> dict[Path, Path]:
    """Keep plugin resources together; expose only their declared skill root."""
    bundles: dict[Path, Path] = {}
    for directory in sorted(root.iterdir()):
        manifest = directory / ".cursor-plugin" / "plugin.json"
        if not directory.is_dir() or directory.name.startswith(".") or not manifest.is_file():
            continue
        metadata = json.loads(manifest.read_text())
        skill_root = (directory / metadata.get("skills", "skills")).resolve()
        if not skill_root.is_relative_to(directory.resolve()) or not skill_root.is_dir():
            raise ValueError(f"Invalid plugin skill root: {manifest}")
        bundles[directory] = skill_root
    return bundles


def discover_skills(root: Path) -> dict[str, Path]:
    """Find skill directories and reject ambiguous duplicate names."""
    skills: dict[str, Path] = {}
    bundles = discover_bundles(root)
    for skill_file in sorted(root.rglob("SKILL.md")):
        skill_dir = skill_file.parent
        if is_hidden_relative_path(skill_dir, root):
            continue
        bundle = next((base for base in bundles if skill_dir.is_relative_to(base)), None)
        if bundle is not None and not skill_dir.resolve().is_relative_to(bundles[bundle]):
            continue

        name = skill_dir.name
        if not name or name in {".", ".."}:
            raise ValueError(f"Invalid skill directory: {skill_dir}")
        if name in skills:
            raise ValueError(
                f"Duplicate skill name {name!r}: {skills[name]} and {skill_dir}. "
                "Skill directory names must be unique."
            )
        skills[name] = skill_dir
    return skills


def ignored(path: Path) -> bool:
    return (
        path.name in IGNORED_DIRECTORY_NAMES
        or path.name in IGNORED_FILE_NAMES
        or path.suffix in IGNORED_FILE_SUFFIXES
    )


def tree_digest(root: Path) -> str:
    """Hash names, contents, executable bits, and symlink targets in a tree."""
    digest = hashlib.sha256()
    if not root.is_dir():
        return ""

    for current, directories, files in os.walk(root, followlinks=False):
        current_path = Path(current)
        directories[:] = sorted(name for name in directories if not ignored(Path(name)))

        for name in sorted(directories + files):
            path = current_path / name
            if ignored(path):
                continue
            relative = path.relative_to(root).as_posix().encode()
            digest.update(relative)
            digest.update(b"\0")

            if path.is_symlink():
                digest.update(b"link\0")
                digest.update(os.readlink(path).encode())
            elif path.is_dir():
                digest.update(b"dir\0")
            elif path.is_file():
                digest.update(b"file\0")
                digest.update(b"x" if os.access(path, os.X_OK) else b"-")
                with path.open("rb") as handle:
                    for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                        digest.update(chunk)
    return digest.hexdigest()


def copy_filter(_directory: str, names: list[str]) -> set[str]:
    return {name for name in names if ignored(Path(name))}


def remove_path(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.exists():
        shutil.rmtree(path)


def install_skill(source: Path, destination: Path, dry_run: bool, linked: bool = False) -> str:
    """Install a skill by atomically replacing the previous directory."""
    if linked:
        if destination.is_symlink() and destination.resolve() == source.resolve():
            return "unchanged"
        action = "updated" if destination.exists() or destination.is_symlink() else "installed"
        if dry_run:
            return action
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary_parent = Path(tempfile.mkdtemp(prefix=".syncSkills-", dir=destination.parent))
        staged = temporary_parent / destination.name
        backup = temporary_parent / "previous"
        try:
            staged.symlink_to(source.resolve(), target_is_directory=True)
            had_previous = destination.exists() or destination.is_symlink()
            if had_previous:
                os.replace(destination, backup)
            try:
                os.replace(staged, destination)
            except BaseException:
                if had_previous:
                    os.replace(backup, destination)
                raise
            remove_path(backup)
        finally:
            remove_path(temporary_parent)
        return action
    source_digest = tree_digest(source)
    if destination.exists() and destination.is_dir():
        if tree_digest(destination) == source_digest:
            return "unchanged"
        action = "updated"
    elif destination.is_symlink() or destination.exists():
        action = "updated"
    else:
        action = "installed"

    if dry_run:
        return action

    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary_parent = Path(tempfile.mkdtemp(prefix=".syncSkills-", dir=destination.parent))
    staged = temporary_parent / destination.name
    backup = temporary_parent / "previous"

    try:
        shutil.copytree(source, staged, symlinks=True, ignore=copy_filter)
        had_previous = destination.is_symlink() or destination.exists()
        if had_previous:
            os.replace(destination, backup)
        try:
            os.replace(staged, destination)
        except BaseException:
            if had_previous and (backup.is_symlink() or backup.exists()):
                os.replace(backup, destination)
            raise
        remove_path(backup)
    finally:
        remove_path(temporary_parent)

    return action


def default_targets() -> list[Path]:
    targets: list[Path] = []
    for configured in DEFAULT_TARGETS:
        target = configured.expanduser()
        # Do not create configuration trees for tools that are not installed.
        if target in ALWAYS_CREATE_TARGETS or target.exists() or target.parent.exists():
            targets.append(target)
    return targets


def normalized_targets(values: Iterable[str] | None) -> list[Path]:
    raw_targets = [Path(value).expanduser() for value in values] if values else default_targets()
    unique: list[Path] = []
    seen: set[Path] = set()
    for target in raw_targets:
        resolved = target.resolve(strict=False)
        if resolved == REPOSITORY_ROOT or REPOSITORY_ROOT in resolved.parents:
            raise ValueError(f"Install target cannot be inside the skills repository: {target}")
        if resolved not in seen:
            seen.add(resolved)
            unique.append(target)
    return unique


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install new skills and update changed skills for local AI tools."
    )
    parser.add_argument(
        "--target",
        action="append",
        metavar="DIRECTORY",
        help="Install into this directory instead of the defaults; may be repeated.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would change without writing anything.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        skills = discover_skills(REPOSITORY_ROOT)
        bundles = discover_bundles(REPOSITORY_ROOT)
        targets = normalized_targets(args.target)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if not skills:
        print(f"No skills found below {REPOSITORY_ROOT}")
        return 0
    if not targets:
        print("No local AI-tool skill directories were found.", file=sys.stderr)
        return 1

    print(f"Found {len(skills)} skill(s). Syncing to {len(targets)} target(s)...")
    results: list[SyncResult] = []
    failed = False

    for target in targets:
        for name, source in skills.items():
            try:
                linked = any(source.resolve().is_relative_to(base) for base in bundles.values())
                action = install_skill(source, target / name, args.dry_run, linked=linked)
                results.append(SyncResult(target, name, action))
                marker = "would be " if args.dry_run and action != "unchanged" else ""
                print(f"  {target}: {name} — {marker}{action}")
            except OSError as error:
                failed = True
                print(f"  {target}: {name} — FAILED: {error}", file=sys.stderr)

    counts = {action: sum(result.action == action for result in results) for action in (
        "installed", "updated", "unchanged"
    )}
    prefix = "Dry run complete" if args.dry_run else "Sync complete"
    print(
        f"{prefix}: {counts['installed']} installed, {counts['updated']} updated, "
        f"{counts['unchanged']} unchanged."
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
