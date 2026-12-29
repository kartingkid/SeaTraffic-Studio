"""Initialise an independent Studio installation from published defaults.

Existing workspace and region directories are never modified. Only the
Studio project directory is affected; no installed X-Plane files are touched.
"""
from pathlib import Path
import os
import shutil
import stat

BASE = Path(__file__).resolve().parent
REQUIRED_WORKSPACE = (
    "routes.txt", "ships.csv", "route_settings.csv",
    "route_assignments.csv", "route_terminals.csv",
)


def _exists(path):
    return os.path.lexists(path)


def _check_tree(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Expected a regular defaults directory: " + str(root))
    for entry in root.rglob("*"):
        mode = entry.lstat().st_mode
        if not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)):
            raise ValueError("Unsupported item in defaults: " + str(entry))


def _check_destination(base, dest):
    for part in dest.relative_to(base).parts:
        base = base / part
        if base.is_symlink():
            raise ValueError("Symbolic link in lighting destination: " + str(base))


def initialise(base=BASE):
    """Return True on first-run initialisation, False for existing workspaces.

    A complete workspace and region seed is required for a fresh install.
    Optional lighting defaults must contain only approved JSON/PNG data,
    stored at their existing paths relative to lighting/. No existing
    lighting file is overwritten, even if a fresh workspace is requested.
    """
    base = Path(base).resolve()
    workspace, regions = base / "workspace", base / "regions"
    # Don't attempt adoption, repair, or migration of an existing user.
    if _exists(workspace) or _exists(regions):
        return False

    lock = base / ".studio-initialising"
    os.mkdir(lock)  # Refuse concurrent first-run initialisation.
    created_trees, created_files, created_dirs = [], [], []
    try:
        if _exists(workspace) or _exists(regions):
            return False
        defaults = base / "defaults"
        if defaults.is_symlink():
            raise ValueError("Defaults directory must not be a symbolic link.")
        for name in ("workspace", "regions"):
            _check_tree(defaults / name)
        for name in REQUIRED_WORKSPACE:
            if not (defaults / "workspace" / name).is_file():
                raise ValueError("Missing default workspace file: " + name)
        lighting = defaults / "lighting"
        seeds = []
        if _exists(lighting):
            _check_tree(lighting)
            for src in sorted(lighting.rglob("*")):
                if src.is_dir():
                    continue
                if src.suffix.lower() not in {".json", ".png"}:
                    raise ValueError("Unexpected lighting seed (JSON/PNG only): " + str(src))
                dest = base / "lighting" / src.relative_to(lighting)
                _check_destination(base, dest)
                if _exists(dest):
                    if not dest.is_file() or dest.read_bytes() != src.read_bytes():
                        raise ValueError("Existing lighting data differs; preserved: " + str(dest))
                    continue
                # Refuse a destination with a non-directory ancestor.
                for parent in dest.parents:
                    if parent == base:
                        break
                    if _exists(parent) and not parent.is_dir():
                        raise ValueError("Lighting destination is obstructed: " + str(parent))
                seeds.append((src, dest))

        # All destinations were checked before writing. Roll back only
        # items created by this run if any ordinary failure occurs.
        for src, dest in seeds:
            missing = []
            parent = dest.parent
            while not _exists(parent):
                missing.append(parent)
                parent = parent.parent
            for folder in reversed(missing):
                folder.mkdir()
                created_dirs.append(folder)
            with dest.open("xb") as out:
                created_files.append(dest)
                with src.open("rb") as inp:
                    shutil.copyfileobj(inp, out)
        for dest in (regions, workspace):
            dest.mkdir()  # Exclusive creation, never adopt existing folders.
            created_trees.append(dest)
            shutil.copytree(defaults / dest.name, dest, dirs_exist_ok=True)
        return True
    except BaseException:
        for dest in reversed(created_trees):
            shutil.rmtree(dest)
        for dest in reversed(created_files):
            dest.unlink(missing_ok=True)
        for folder in reversed(created_dirs):
            folder.rmdir()
        raise
    finally:
        lock.rmdir()
