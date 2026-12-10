#!/usr/bin/env python3
"""
Edit-rate ledger: how much a person changed each stage output the agent wrote.

  python3 _tools/ledger.py snap <run> <stage>     after the agent writes the output: keep a copy
  python3 _tools/ledger.py record <run> <stage>   before a step runs: log every earlier output's edits
  python3 _tools/ledger.py selftest

`snap` copies the stage's output/ files into <stage>/.snapshot.json (out of output/, so Status and
lineage never see it). `record` compares each pending snapshot with the files as they are now,
appends one line to _eval/ledger.jsonl, and deletes the snapshot. <stage> is the step about to run:
if it still has a pending snapshot, the person is re-running it, so its last output was rejected.

A row holds metrics only, never content:
  {"date", "run", "pipeline", "stage", "engine", "outcome", "edit_ratio", "check"}
  outcome     approved (nothing changed) | edited | rejected (re-run, or output deleted)
  edit_ratio  0 to 1: the share of lines the person changed (difflib); 1 when rejected
  check       first word of <stage>/check.md (pass | fail), or "human" when there is none

No third-party modules. Runs on the stock macOS python3.
"""

from __future__ import annotations

import difflib
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runs as runs_mod  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "_eval" / "ledger.jsonl"
SNAPSHOT = ".snapshot.json"


def outputs(stage_dir: Path) -> dict[str, str]:
    out = stage_dir / "output"
    if not out.is_dir():
        return {}
    return {str(p.relative_to(out)): p.read_text(encoding="utf-8", errors="replace")
            for p in sorted(out.rglob("*"))
            if p.is_file() and p.name not in (".DS_Store", ".gitkeep")}


def edit_ratio(before: dict[str, str], after: dict[str, str]) -> float:
    def lines(files: dict[str, str]) -> list[str]:
        return [l for name in sorted(files) for l in [f"## file {name}", *files[name].splitlines()]]
    sm = difflib.SequenceMatcher(None, lines(before), lines(after), autojunk=False)
    return round(1 - sm.ratio(), 3)


def run_dir_named(run: str) -> Path:
    """A run by path, folder name, number or unique partial name, at any depth (see runs.py)."""
    return runs_mod.find_run(run, ROOT) or ROOT / run


def stage_dir(run: str, stage: str) -> Path:
    path = (run_dir_named(run) / stage).resolve()
    if ROOT not in path.parents or not path.is_dir():  # no paths outside the workspace
        sys.exit(f"no stage folder {run}/{stage}")
    return path


def snap(run: str, stage: str) -> None:
    d = stage_dir(run, stage)
    files = outputs(d)
    if not files:
        sys.exit(f"{run}/{stage} has no output to snapshot")
    (d / SNAPSHOT).write_text(json.dumps(files), encoding="utf-8")


def engine_version() -> str:
    m = re.search(r"^version (\S+)", (ROOT / "engine.manifest").read_text(encoding="utf-8"), re.M) \
        if (ROOT / "engine.manifest").is_file() else None
    return m.group(1) if m else "unknown"


def pipeline_of(run_dir: Path) -> str:
    ident = run_dir / "CLAUDE.md"
    m = re.search(r"\*\*Pipeline:\*\*\s*(.+)", ident.read_text(encoding="utf-8")) if ident.is_file() else None
    return m.group(1).strip().strip("`").strip() if m else "discovery"


def record(run: str, next_stage: str) -> list[dict]:
    run_dir = stage_dir(run, ".")
    rows = []
    for snapfile in sorted(run_dir.glob(f"*/{SNAPSHOT}")):
        d = snapfile.parent
        before = json.loads(snapfile.read_text(encoding="utf-8"))
        after = outputs(d)
        rejected = d.name == next_stage or not after
        ratio = 1.0 if rejected else edit_ratio(before, after)
        check = d / "check.md"
        rows.append({
            "date": date.today().isoformat(), "run": run_dir.name, "pipeline": pipeline_of(run_dir),
            "stage": d.name, "engine": engine_version(),
            "outcome": "rejected" if rejected else ("approved" if ratio == 0 else "edited"),
            "edit_ratio": ratio,
            "check": (check.read_text(encoding="utf-8").split() or ["human"])[0].rstrip(":")
                     if check.is_file() else "human",
        })
    if rows:
        with LEDGER.open("a", encoding="utf-8") as f:
            f.writelines(json.dumps(r) + "\n" for r in rows)
        for r in rows:  # delete only after the rows are safely written
            (run_dir / r["stage"] / SNAPSHOT).unlink()
    return rows


def read_rows(path: Path = LEDGER) -> list[dict]:
    """Every readable row; a line that is not JSON is skipped."""
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def selftest() -> None:
    assert edit_ratio({"a.md": "x\ny"}, {"a.md": "x\ny"}) == 0
    assert 0 < edit_ratio({"a.md": "x\ny\nz"}, {"a.md": "x\nY\nz"}) < 1
    assert edit_ratio({"a.md": "x"}, {"b.md": "y"}) == 1
    print("ledger selftest ok")


def main() -> None:
    args = sys.argv[1:]
    if args == ["selftest"]:
        return selftest()
    if len(args) != 3 or args[0] not in ("snap", "record"):
        sys.exit(__doc__)
    if args[0] == "snap":
        snap(args[1], args[2])
    else:
        for r in record(args[1], args[2]):
            print(f"ledger: {r['run']}/{r['stage']} {r['outcome']} ({r['edit_ratio']:.0%} changed)")


if __name__ == "__main__":
    main()
