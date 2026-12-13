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
FILES = (*LEGACY_FILES, "LICENSE")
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
        # A pre-license installation must still match its original stamp.
        current = fingerprint(dest, FILES if (dest / "LICENSE").exists() else LEGACY_FILES)
        if current != (dest / STAMP).read_text().strip():
            raise ValueError("Local edits detected. Review the installed skill first")
        if current == revision:
            print("Already up to date")
            return
        if not update:
            raise ValueError("Use --update to replace a managed copy")
        if any(p.is_file() and p.relative_to(dest).as_posix() not in (*FILES, STAMP)
               for p in dest.rglob("*")):
            raise ValueError("Extra files detected. Review the installed skill first")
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
