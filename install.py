"""Install the human-text-generator skill in one project. Does not modify project settings."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sys
import tempfile

NAME = "human-text-generator"
SRC = Path(__file__).resolve().parent / "skills" / NAME
LEGACY_FILES = ("SKILL.md", "agents/openai.yaml", "references/style.md", "scripts/check_copy.py")
LICENSED_FILES = (*LEGACY_FILES, "LICENSE")
SCREEN_FILES = (*LICENSED_FILES, "references/screens.md", "scripts/contrast.py")
FILES = (*SCREEN_FILES, "references/marketing.md")
STAMP = ".human-text-generator.sha256"


def fingerprint(directory, files=FILES):
    digest = hashlib.sha256()
    for name in files:
        data = (directory / name).read_bytes()
        digest.update(hashlib.sha256(data).digest())
    return digest.hexdigest()


def install(project, update=False):
    base = project.resolve(strict=True)
    if not base.is_dir():
        raise ValueError("Target must be a project directory")
    dest = base / ".agents" / "skills" / NAME
    if dest.resolve() != dest:
        raise ValueError("Choose a target without symlinks in the skill path")
    revision = fingerprint(SRC)
    if dest.exists():
        if not (dest / STAMP).is_file() or any(p.is_symlink() for p in dest.rglob("*")):
            raise ValueError("Refusing to overwrite an unmanaged installation")
        # Match complete previous packages only. Never replace untracked local files.
        paths = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
        manifest = next((v for v in (FILES, SCREEN_FILES, LICENSED_FILES, LEGACY_FILES)
                         if paths == set(v) | {STAMP}), None)
        if manifest is None:
            raise ValueError("Extra files detected or managed files missing. Review the installed skill first")
        current = fingerprint(dest, manifest)
        if current != (dest / STAMP).read_text().strip():
            raise ValueError("Local edits detected. Review the installed skill first")
        if current == revision:
            print("Already up to date")
            return
        if not update:
            raise ValueError("Use --update to replace a managed copy")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage, backup = Path(tmp) / "new", Path(tmp) / "old"
        for name in FILES:
            (stage / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SRC / name, stage / name)
        (stage / STAMP).write_text(revision + "\n")
        if dest.exists():
            dest.rename(backup)
        try:
            stage.rename(dest)
        except OSError:
            if backup.exists():
                backup.rename(dest)
            raise
    print("Installed", dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args()
    try:
        install(args.project, args.update)
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
