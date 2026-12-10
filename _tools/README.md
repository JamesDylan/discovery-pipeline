# _tools — scripts the process runs

Stage contracts call these as steps. They are part of making the work, not checking it; checking is
`_eval/`. Each one is free and uses no model. An agent runs them when a contract says so; a person
never has to.

## `./digest` — release PRD digest

A feature run needs its release PRD's IDs and the one-line meaning of each, not the whole document.
`./digest <release-run>` reads `04_prd/output/prd.md` and writes `prd-digest.md` beside it: header,
terms, which source wins, business rules, access, business requirements (no acceptance criteria),
open questions (closed ones as IDs only), screens, features and metrics.

**Who runs it, and when.** The agent, as a step in these stage contracts:

| Stage | When |
|---|---|
| `release-prd/04_prd` | Last step, after writing or revising `prd.md` |
| `release-prd/05_review` | After a review change is written back into `prd.md` |
| `feature-prd/00_intake`, `01_behaviour`, `02_prd` | Before reading the digest, with the `Upstream:` path. Covers a hand edit to `prd.md` |

Running it when the digest is current changes nothing, so a stage can always run it.

**How it finds things.** By heading and table column, so it is not tied to one template. Generic
defaults live in `prd_digest.py`. A house overrides them in a ` ```prd-rules ` block in
`_shared/prd-principles.md`, as lines of `id.<kind>: regex` (kinds: `requirement`, `question`,
`metric`, `feature`) or `section.<name>: regex`.
`./eval prd` reads the same block for the house value lists (see `_eval/README.md`).

**How the eval checks it.** The digest's first line holds a hash of the PRD it was built from.
`./eval` reports `prd.digest-missing` and `prd.digest-stale` when the digest does not match, and
`prd.digest-fixture` when the parser no longer produces `_eval/fixtures/prd-digest/expected-digest.md`.

`./digest --file <prd> [--out <file>]` digests any PRD, for trying it on a real one.

## `ledger.py` — edit-rate ledger

Records how much a person changed each stage output, so each stage and pipeline has an edit rate. `work` runs it at two points (`AGENTS.md`, steps 4 and 5):

| When | Command | What it does |
|---|---|---|
| After the agent writes a stage output | `python3 _tools/ledger.py snap <run> <stage>` | Copies `output/` into `<stage>/.snapshot.json`, outside `output/` |
| Before the next step runs | `python3 _tools/ledger.py record <run> <step>` | Compares each pending snapshot with the output now, adds one line per stage to `_eval/ledger.jsonl`, deletes the snapshot |

A line holds metrics only, never content: date, run, pipeline, stage, engine version, outcome, edit ratio and check result. The outcome is `approved` if nothing changed and `edited` if something did. It is `rejected` if the output was deleted, or if `<step>` still has a pending snapshot, which means the step is being re-run. The edit ratio is the share of lines changed, from 0 to 1. The check result is the first word of `check.md`, or `human`.

`./eval` reports the counts as `ledger.edit-rate`. The ledger belongs to the instance: commit it there; the engine never ships one. Terminal folders (`99-…`) are not logged, and the last step of a run is logged only if `work` runs on that run again. `python3 _tools/ledger.py selftest` checks the ratio maths.

## `runs.py` — find runs at any depth

The one rule for what a run is, used by `./eval`, `./digest` and `ledger.py`. A run is a folder
named `NN-<slug>` that holds a `CLAUDE.md` and stage folders (`NN_<name>/`). A terminal folder is a
`NN-<slug>` folder with a `CLAUDE.md` whose name a pipeline lists under `terminal_folders` in
`_eval/checks.json` (or `checks.local.json`). Both are found at any depth, so a workspace can keep
them in any folders. Folders whose name starts with `_` or `.`, and `node_modules`, are skipped.

```
python3 _tools/runs.py              every run and terminal folder, one path per line
python3 _tools/runs.py <name>       the run a name, number, partial name or path points at
python3 _tools/runs.py selftest     flat, nested, moved terminal folder, excluded folders
```

## `viz.py` and `links.py` — a map of the workspace

A picture of which file feeds which. Use it to see a pipeline's shape, or to spot a contract that loads something it shouldn't. It changes nothing, and no stage runs it.

```
python3 -I _tools/links.py . --skip _plans --skip _reference --graph _eval/report/graph.jsonl
python3 -I _tools/viz.py _eval/report/graph.jsonl
```

This writes `_eval/report/viz.html`. Open it in a browser. The page loads its graph library from the internet. A node is a `.md` file. An edge is a markdown link, an `@` import, or a backticked path under a contract's Inputs heading. Template contracts are read as if they were a run at the root, the way `./eval` reads them.

`links.py` also prints the paths it can't resolve. Ignore that list: `./eval` is the checker. A template stage has no `output/` yet, so its upstream outputs always look missing.

Both scripts come from [icm-architect](https://github.com/RinDig/icm-architect) at commit `8bc2f56`, under the MIT licence (`LICENSE-icm-architect`). `links.py` has two local edits, marked `discovery-pipeline:`. The first keeps `_templates/` in the graph. The second turns backticked Inputs paths into edges.
