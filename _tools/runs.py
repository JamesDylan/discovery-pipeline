#!/usr/bin/env python3
"""
Find runs and terminal folders wherever they sit in the workspace. Standard library only.

A run is a folder named `NN-<slug>` that holds a `CLAUDE.md` and at least one stage folder
(`NN_<name>/`). A terminal folder is a `NN-<slug>` folder with a `CLAUDE.md` whose name a pipeline
lists under `terminal_folders` in `_eval/checks.json` (e.g. `99-vision-synthesis`). Both are found
at any depth. Folders whose name starts with `_` or `.`, and `node_modules`, are never searched,
and nothing inside a found folder is searched.

    python3 _tools/runs.py            list runs and terminal folders, one path per line
    python3 _tools/runs.py <name>     the run a name, partial name or path points at
    python3 _tools/runs.py selftest
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUMBERED = re.compile(r"^\d+-[a-z0-9-]+$")
STAGE = re.compile(r"^\d{2}[a-z]?_[a-z0-9-]+$")


def terminal_names(root: Path = ROOT) -> set[str]:
    """Terminal folder names from checks.json and the instance's checks.local.json."""
    names = set()
    for f in ("checks.json", "checks.local.json"):
        path = root / "_eval" / f
        if path.is_file():
            spec = json.loads(path.read_text(encoding="utf-8"))
            for p in spec.get("pipelines", {}).values():
                names.update(Path(t).name for t in p.get("terminal_folders", []))
    return names


def numbered_folders(root: Path = ROOT) -> list[Path]:
    """Every `NN-<slug>` folder that holds a CLAUDE.md, at any depth, sorted by folder name."""
    found = []

    def walk(d: Path) -> None:
        try:
            children = sorted(d.iterdir())
        except OSError:
            return
        for p in children:
            if not p.is_dir() or p.is_symlink() or p.name.startswith(("_", ".")) \
                    or p.name == "node_modules":
                continue
            if NUMBERED.match(p.name) and (p / "CLAUDE.md").is_file():
                found.append(p)
            else:
                walk(p)

    walk(root)
    return sorted(found, key=lambda p: p.name)


def is_run(p: Path) -> bool:
    return any(c.is_dir() and STAGE.match(c.name) for c in p.iterdir())


def runs(root: Path = ROOT) -> list[Path]:
    terminals = terminal_names(root)
    return [p for p in numbered_folders(root) if p.name not in terminals and is_run(p)]


def terminal_folders(root: Path = ROOT) -> list[Path]:
    terminals = terminal_names(root)
    return [p for p in numbered_folders(root) if p.name in terminals]


def find_run(name: str, root: Path = ROOT, quiet: bool = False) -> Path | None:
    """
    A run by a path from the workspace root or any path inside it (such as an `Upstream:` value),
    by exact folder name, by number (`47`), or by a unique part of its name (`churn`). None if
    nothing or more than one run matches.
    """
    name = name.removeprefix("./").strip("/")
    parts = name.split("/")
    if not name or name.startswith(".") or ".." in parts:
        return None  # nothing outside the workspace
    all_runs = runs(root)
    for i in range(len(parts), 0, -1):  # a path from the root, into or at a run
        if root.joinpath(*parts[:i]) in all_runs:
            return root.joinpath(*parts[:i])
    key = next((p for p in parts if NUMBERED.match(p)), parts[0] if len(parts) == 1 else "")
    if not key:
        return None
    hits = [p for p in all_runs if p.name == key] \
        or ([p for p in all_runs if p.name.split("-")[0].lstrip("0") == key.lstrip("0")]
            if key.isdigit() else [p for p in all_runs if key in p.name])
    if len(hits) == 1:
        return hits[0]
    if hits and not quiet:
        print(f"'{name}' matches more than one run: "
              f"{', '.join(sorted(str(h.relative_to(root)) for h in hits))}", file=sys.stderr)
    return None


def selftest() -> None:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "_eval").mkdir()
        (root / "_eval" / "checks.json").write_text(json.dumps(
            {"pipelines": {"discovery": {"terminal_folders": ["99-vision-synthesis"]}}}))

        def make(path: str, stage: str | None = "01_frame") -> None:
            (root / path).mkdir(parents=True)
            (root / path / "CLAUDE.md").write_text("# x\n")
            if stage:
                (root / path / stage).mkdir()

        make("01-flat")                              # flat run at the root
        make("x/y/03-nested-run")                    # nested at any depth
        make("Across/99-vision-synthesis", None)     # terminal folder, moved
        make("_templates/discovery-copy/05-tmpl")    # excluded: engine folder
        make(".hidden/06-dot")                       # excluded: dot-folder
        make("a/node_modules/07-nm")                 # excluded: node_modules
        make("08-no-stage", None)                    # not a run: no stage folder
        (root / "09-no-claude" / "01_frame").mkdir(parents=True)  # not a run: no CLAUDE.md
        make("01-flat/sub/10-inside")                # inside a run: not searched

        names = [p.name for p in runs(root)]
        assert names == ["01-flat", "03-nested-run"], names
        assert [p.relative_to(root).as_posix() for p in terminal_folders(root)] \
            == ["Across/99-vision-synthesis"]
        assert find_run("03-nested-run", root) == root / "x/y/03-nested-run"
        assert find_run("nested", root) == root / "x/y/03-nested-run"
        assert find_run("3", root) == root / "x/y/03-nested-run"
        assert find_run("x/y/03-nested-run/01_frame/output/a.md", root) == root / "x/y/03-nested-run"
        assert find_run("03-nested-run/01_frame/output/a.md", root) == root / "x/y/03-nested-run"
        assert find_run("01-flat", root) == root / "01-flat"
        assert find_run("-", root, quiet=True) is None   # ambiguous
        assert find_run("../01-flat", root) is None
        assert find_run("vision", root) is None          # terminal folders are not runs
    print("runs selftest ok")


def main(argv: list[str]) -> int:
    if argv == ["selftest"]:
        selftest()
        return 0
    if argv:
        run = find_run(argv[0])
        if not run:
            print(f"no single run matches '{argv[0]}'", file=sys.stderr)
            return 1
        print(run.relative_to(ROOT).as_posix())
        return 0
    for p in sorted(runs() + terminal_folders(), key=lambda p: p.name):
        print(p.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
