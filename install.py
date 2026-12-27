#!/usr/bin/env python3
"""Copy reviewed local skills to an agent directory. Existing installs are preserved."""
import argparse
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile

LIBRARY = Path(__file__).resolve().parent / "skills"
PATHS = {"codex": ".agents/skills", "antigravity": ".agents/skills", "claude": ".claude/skills"}
SKIP = {"__pycache__", ".DS_Store", "Thumbs.db", "desktop.ini"}


def check_local(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Links and junctions are unsupported: {path}")
    if not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode)):
        raise ValueError(f"Expected a regular file or directory: {path}")


def discover(library):
    check_local(library)
    skills = {}
    for folder in sorted(library.iterdir()):
        if folder.name in SKIP:
            continue
        check_local(folder)
        name = folder.name
        if (len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
                or not (folder / "SKILL.md").is_file()):
            raise ValueError(f"Invalid skill folder: {folder}")
        check_local(folder / "SKILL.md")
        skills[name] = folder
    if not skills:
        raise ValueError("No skills found")
    return skills


def files(folder):
    """Inspect each entry before descending, including Windows junctions."""
    check_local(folder)
    for entry in sorted(folder.iterdir()):
        if entry.name in SKIP or entry.suffix in (".pyc", ".pyo"):
            continue
        check_local(entry)
        if entry.name.lower() in (".git", "private", "client-work") or entry.name.lower().startswith(".env"):
            raise ValueError(f"Unexpected private content: {entry}")
        if entry.is_dir():
            yield from files(entry)
        else:
            yield entry


def destinations(base, agent):
    if not base.is_dir():
        raise ValueError("Choose an existing project or home directory")
    roots = dict.fromkeys(PATHS.values()) if agent == "all" else [PATHS[agent]]
    for relative in roots:
        parent = base
        for part in Path(relative).parts:
            parent = parent / part
            if os.path.lexists(parent):
                check_local(parent)
                if not parent.is_dir():
                    raise ValueError(f"Expected a directory: {parent}")
        yield parent


def install(sources, base, agent, dry):
    # Accept the original single-directory Python API as well as a batch.
    if isinstance(sources, Path):
        sources = [sources]
    parents = list(destinations(base.resolve(strict=True), agent))
    plan = {}
    for source in sources:
        entries = [p.relative_to(source) for p in files(source)]
        if Path("SKILL.md") not in entries or not (source / "SKILL.md").stat().st_size:
            raise ValueError(f"Missing or empty SKILL.md in {source}")
        for parent in parents:
            target = parent / source.name
            if parent.is_relative_to(source.resolve()) or parent.is_relative_to(LIBRARY.resolve()):
                raise ValueError("Choose a destination outside the skill library")
            if os.path.lexists(target):
                raise FileExistsError(f"Already exists, no files changed: {target}")
            plan[target] = source, entries

    for target, (source, entries) in plan.items():
        if dry:
            print("Would copy to", target)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
            stage = Path(tmp) / "files"
            for rel in entries:
                dest = stage / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source / rel, dest)
                if dest.read_bytes() != (source / rel).read_bytes():
                    raise OSError(f"Copy verification failed: {rel}")
            if os.path.lexists(target):
                raise FileExistsError(target)
            stage.rename(target)
        print("Installed", target)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("agent", nargs="?", choices=[*PATHS, "all"], help="Agent or all agents")
    cli.add_argument("--list", action="store_true", help="List available skill names")
    selection = cli.add_mutually_exclusive_group()
    selection.add_argument("--skill", action="extend", nargs="+", metavar="NAME", help="One or more names")
    selection.add_argument("--all", action="store_true", help="Select every skill")
    scope = cli.add_mutually_exclusive_group()
    scope.add_argument("--project", type=Path, help="Existing project directory")
    scope.add_argument("--personal", "--user", action="store_true", help="Use the current user's home")
    cli.add_argument("--dry-run", action="store_true", help="Check the full plan without writing")
    args = cli.parse_args()
    try:
        available = discover(LIBRARY)
        if args.list:
            print(*available, sep="\n")
            return
        if not args.agent or not (args.project or args.personal):
            cli.error("Choose an agent and either --project PATH or --personal")
        if not args.skill and not args.all and len(available) > 1:
            cli.error("Choose --skill NAME ... or --all")
        names = dict.fromkeys(args.skill or available)
        unknown = names.keys() - available.keys()
        if unknown:
            cli.error("Unknown skill(s): " + ", ".join(sorted(unknown)))
        base = Path.home() if args.personal else args.project.expanduser()
        install([available[name] for name in names], base, args.agent, args.dry_run)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
