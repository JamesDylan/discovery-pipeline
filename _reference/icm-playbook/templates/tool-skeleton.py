"""Skeleton for workspace tools. Copy it into tools/_common.py and adapt.
Patterns: root-relative paths, one-arg CLIs, error tails, versioned outputs, STATUS ticks, config with defaults."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"          # rename to videos/, reports/, etc.

def run_dir(slug: str) -> Path:
    p = RUNS / slug
    if p.exists():
        return p
    m = sorted(RUNS.glob(f"*{slug}*"))
    if len(m) == 1:
        return m[0]
    sys.exit(f"Run '{slug}' not found. Have: {[x.name for x in RUNS.iterdir() if x.is_dir()]}")

def resolve(rdir: Path, rel: str) -> Path:
    return ROOT / rel if rel.startswith("assets/") else rdir / rel

def run(cmd, cwd=None):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if r.returncode:
        sys.stderr.write("Failed: " + " ".join(map(str, cmd)) + "\n" + "\n".join(r.stderr.splitlines()[-20:]) + "\n")
        sys.exit(1)
    return r

def next_version(folder: Path, stem: str, ext: str) -> Path:
    n = 1 + len(list(folder.glob(f"{stem}_v*{ext}")))
    return folder / f"{stem}_v{n}{ext}"

def tick(rdir: Path, stage: str, note: str):
    s = rdir / "STATUS.md"
    if s.exists():
        s.write_text("\n".join((ln.replace("- [ ]", "- [x]", 1) + f" — {note}") if ln.startswith(f"- [ ] {stage}") else ln
                               for ln in s.read_text().splitlines()) + "\n")

# doctor.py pattern:
#   line(name, passed, detail, required=True) -> prints [PASS]/[FAIL]/[WARN]; exit 1 if any required FAIL
