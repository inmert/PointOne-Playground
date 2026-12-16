"""List or scaffold experiments without importing any receiver code."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"
RESERVED = {"con", "prn", "aux", "nul"} | {
    f"{name}{i}" for name in ("com", "lpt") for i in range(1, 10)
}


def catalog(root: Path):
    """Use each folder's README as the index, so there is no registry to maintain."""
    for folder in sorted(root.iterdir()):
        if folder.name.startswith(("_", ".")) or not (folder / "main.py").is_file():
            continue
        readme = folder / "README.md"
        title = readme.read_text(encoding="utf-8").partition("\n")[0] if readme.exists() else ""
        yield folder.name, title.removeprefix("# ").strip() or folder.name


def create(root: Path, name: str) -> Path:
    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", name) or name in RESERVED:
        raise ValueError("Choose a lowercase name such as path-logger, starting with a letter.")
    template = root / "_template"
    files = {}
    title = name.replace("-", " ").capitalize()
    for filename in ("README.md", "main.py"):
        text = (template / filename).read_text(encoding="utf-8")
        files[filename] = text.replace("{{slug}}", name).replace("{{title}}", title)
    folder = root / name
    folder.mkdir()  # Never merge into or overwrite an existing experiment.
    for filename, text in files.items():
        (folder / filename).write_text(text, encoding="utf-8")
    return folder


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list", help="show experiment folders and titles")
    commands.add_parser("new", help="create a folder from _template").add_argument("name")
    args = parser.parse_args()
    if args.action == "list":
        for name, title in catalog(EXPERIMENTS):
            print(f"{name:24} {title}")
        return
    try:
        folder = create(EXPERIMENTS, args.name)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"Created {folder}. Edit README.md and main.py.")


if __name__ == "__main__":
    main()
