# Pipeline workspace

Umbrella workspace. Runs (`NN-<slug>/`) each follow one **pipeline** — a method kept blank in
`_templates/<pipeline>/` — and share one reference layer in `_shared/`. The product and company are
named in `_shared/product-context.md`, never here. This file is a catalog: it points at things and
holds almost nothing. It knows no pipeline's stages; each pipeline's `CONTEXT.md` declares its own.

**Finding runs.** A run is a folder named `NN-<slug>` that holds a `CLAUDE.md` and stage folders
(`NN_<name>/`). It may sit at any depth: at the workspace root by default, or wherever this
workspace keeps them. A terminal folder (`99-vision-synthesis`, `100-report`,
`101-prototype-handoff`) is found by its name, wherever it sits. Never look inside folders whose
name starts with `_` or `.`, or in `node_modules`. `python3 _tools/runs.py` lists them all;
`python3 _tools/runs.py <name>` resolves one name. Paths that start with `_shared/` or a run's
folder are from the workspace root, wherever the file naming them sits. Paths that start with `../`
are relative to the file.

## Route by task

| I am… | Go to |
|---|---|
| Working a run | `<run>/CONTEXT.md` — list runs with `python3 _tools/runs.py` |
| Choosing or comparing pipelines | `CONTEXT.md` |
| Running a pipeline's terminal folder (e.g. `99-…`) | that folder's `CONTEXT.md` |
| Starting a new run | `new <pipeline> [name]` — see Commands below |
| Looking for rules, brief, context, decisions | `_shared/CONTEXT.md` |
| Designing or changing a pipeline | `AUTHORING.md` |
| Asked how to use the workspace, start a run, or run a stage | `README.md` |
| Facilitating a discovery programme, workshop, or solo test | `RUNBOOK.md` |
| Checking whether the folders still work after editing them | `./eval` — see `_eval/README.md` |
| Running a script a stage contract names (e.g. `./digest`) | `_tools/README.md` |

## Commands

Users type these at the workspace root. Treat close variants ("start a run called…", "what's
next on…") as the same command. `<run>` may be a number or a partial name, at any depth: `onboarding` and `4` both
match `04-onboarding-checklist`. If it matches more than one run, ask which.

A run's pipeline is the `Pipeline:` line in its `CLAUDE.md`. If the line is missing, it is
`discovery`. The pipeline's **running order** is the table in `_templates/<pipeline>/CONTEXT.md`:
each stage is `core`, `live` or `optional`, and any **Gates** are listed under the table. Always
read the running order from the template, not the run's copy — the template is the method.

**`new <pipeline> [name]`** — start a run. Ask **at most three questions** in all, in plain words,
one at a time (per `_shared/operating-principles.md`). Never put an internal term in a question:
not "slug", "upstream", "identity", "pipeline" or "stage". Everything not asked takes a default the
person can change later in the run's `CLAUDE.md`. Don't invent answers.
1. If `<pipeline>` is missing or is not a folder in `_templates/`, list the pipelines (one line
   each, from `CONTEXT.md`) and ask which kind of work this is. This counts as a question.
2. Where it goes, first match wins: a `Runs folder for <pipeline>:` line in `_shared/CONTEXT.md`;
   the `Runs folder:` line in `_templates/<pipeline>/CLAUDE.md`; the `Runs folder:` line in
   `_shared/CONTEXT.md`; the workspace root. A `<name>` segment in the path is a placeholder:
   `<pipeline>` is the pipeline; fill any other from what the person already said, else ask
   "Which <name> is this for?" listing the folders that already exist at that level (this counts
   as a question). Otherwise never ask.
3. The folder name (`<slug>`): use the name the person gave; otherwise pick a short one yourself
   (lowercase, hyphens) from the problem. Never ask for it. Number: one more than the highest `NN`
   used by any run, wherever it sits (`python3 _tools/runs.py`), skipping numbers that a terminal
   folder uses (e.g. `99`-`101`). Pad to 2 digits. Copy `_templates/<pipeline>` to
   `<runs folder>/NN-<slug>`.
4. Ask, in this order, until three questions in all have been asked:
   a. **"What problem do you want to look at? A sentence or two is plenty."** Fill the title and the
      one-line problem (or the pipeline's equivalent: release, feature). Skip it when the
      person already gave the problem; if they also gave "Anything else the agent should know", skip c too.
   b. **"Does this build on earlier work?"** Ask only when another run has an output file; name
      the most likely one in plain words ("the onboarding-checklist discovery"). Write its path
      from the workspace root to `Upstream:` (e.g. `NN-<slug>/04_prd/output/prd.md`), or `none`,
      and check the path exists. With nothing to build on, write `none` without asking.
      **Pre-filled intake.** If `Upstream:` is the PRD a release run's `04_prd` wrote, and
      `feature-intakes/<slug>.md` sits beside it, copy that file to
      `<new run>/00_intake/output/intake.md` and fill the run's title,
      `Feature:` and `Release:` from it. If no intake matches `<slug>` but the folder holds others,
      this question becomes "Which of these features is it?", listing them, or none.
   c. **"Anything else the agent should know? For example, where to look for ideas, or the edge
      cases that matter. 'No' is fine."** If the identity has the `Anything else the agent should
      know?` section, write the answer under the stage it fits. If the answer is no, or the
      question was not asked, delete the whole section.
5. Defaults for the rest, without asking: a person's role (Product, owner) is the person you are
   talking to (`git config user.name`); a role nobody named is `not named yet`. A field you can
   draft from the problem answer (sphere of influence, questions in scope), draft it and end it
   with `(draft)`. Anything else keeps its placeholder; `work` asks when a step needs it.
6. Stop. Do not start a step in this session. Say, in two lines: "Your <pipeline> is set up as run
   NN. Start a new chat and type `work NN`." and "I filled <the defaults>; change anything in
   `<path>/CLAUDE.md`." If the intake was pre-filled, quote the `00_intake` **Human check** and say
   `work` will propose the next step.

**`status [run]`** — report where things stand. Read only.
1. Run the Status command below (or its run-scoped equivalent).
2. Group runs by pipeline. Per run: steps done, steps not run, and the next step `work` would
   propose (the earliest open one), and any open step that sits before a finished one. Flag any unfilled `<…>` placeholder in the run's `CLAUDE.md`.
3. Show `optional` steps and terminal folders as "not run", never as incomplete. Don't open any
   output file.
4. Mention any `lineage.stale` warning from the last `./eval` — an output built on an input that
   has since changed — and any `prd.digest-stale` or `prd.digest-missing`. The fix for those is
   `./digest <run>`.

**`work <run>`** — guided: run the next step.
1. If the run's `CLAUDE.md` still has placeholders, ask for those first, in plain words.
2. Work out the next step from the running order: the earliest `core` or `live` step with no
   output. Nothing done → the first step. All `core` and `live` steps done → offer the
   `optional` ones, or stop. Before a step, honour any Gate that names it. If the next step is
   `live`, say it is a live meeting and offer to help prepare or write up the output instead.
   **Gaps.** If an open `core` or `live` step comes before a step that has output, say so
   plainly (for example: "Engineering refinement is still open, but later steps are done"),
   then propose the earliest open step, not the step after the last finished one.
3. Propose it in one line with the reason, and ask the user to confirm or name another step
   (for example, to carry on past the gap).
4. First run `python3 _tools/ledger.py record <run> <step>`. It logs how much the person changed
   the outputs of earlier steps (see the edit-rate ledger in `_tools/README.md`). Then run that step
   exactly as its `CONTEXT.md` says.
5. When the output file is written, run `python3 _tools/ledger.py snap <run> <step>`, then the
   step's check. A **Human check**: stop, quote it, tell the user to edit the output if they disagree. A **Check** (a script or model): run it as written;
   it writes `check.md` in the stage folder, first line `pass` or `fail: <why>`. On `fail`, stop and
   quote the line. Then say it plainly, with the step's number and the run's number:
   "Step 1 is done. Start a new chat and type `work 47`."
   **Never run a second step in the same session.**

**`work <run>/<step>`** — manual: run one named step. Go straight to step 4 above, then step 5.
If a named input is missing, follow the run's `CONTEXT.md` rule — name the missing step, don't guess.

**`work <terminal folder>`** (e.g. `work 99-…`) — run that folder's `CONTEXT.md`. Same stop rule
as step 5.

## Before acting in any folder

Load `_shared/operating-principles.md`, `_shared/house-view.md` and `_shared/writing-style.md`. Load nothing else unless the
stage contract's **Inputs** list names it by path. Do not crawl the workspace.

## Status

From the workspace root, at any depth:

```
find . \( -name '_*' -o -name '.?*' -o -name node_modules \) -prune -o -path '*/[0-9]*-*/output/*' -prune -print
```

A file listed means that step is done: `<run>/NN_<stage>/output/<file>` for a stage, `<terminal
folder>/output/<file>` for a terminal folder. `_templates/` holds the blank methods and is never
"done". There is no other status tracker.

```
find . \( -name '_*' -o -name '.?*' -o -name node_modules \) -prune -o -path '*/[0-9]*-*/[0-9]*_*/check.md' -exec head -1 {} +
```

A step whose `check.md` says `fail` is not done: report the reason, and `work` proposes that step
again.

## Walk test

An agent with no memory must be able to orient, act, and report status from these files alone.
If it cannot, the files are wrong — not the agent. Re-run this test after any structural change.

`./eval` automates the mechanical half of it — contracts, input paths, output filenames, drift from
the template, stale outputs. `./eval legibility` then has a local model execute a stage, which tests
whether the contract is unambiguous enough to follow; both of these are free, so run them while
editing. `./eval behaviour` runs stages against a fixture and grades what they produce, which costs
tokens and is the checkpoint rather than the loop. Details in `_eval/README.md`.

None of it replaces watching a real person work a run — no script can test that. They catch the
breakages that are silent.
