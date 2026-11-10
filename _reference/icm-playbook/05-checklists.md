# 05 — Checklists and anti-patterns

## Build checklist (before handing over)
**Structure**
- [ ] `CLAUDE.md` (L0) has a first-run check, a folder map with layers, and numbered working rules
- [ ] `AGENTS.md` points to `CLAUDE.md` (works in Codex and other tools)
- [ ] `CONTEXT.md` (L1) routing covers: setup, each stage, "what's next?", "show me an example", "change how X works"
- [ ] Every stage folder has a `CONTEXT.md` with Job / Inputs table / Process / Outputs / Gate (200–500 tokens)
- [ ] Every Inputs row names an exact file, and a section where relevant
- [ ] Every output path is exact and inside the run folder
- [ ] Factory (`_config/`, `shared/`, `stages/`) and product (runs) are physically separate
- [ ] `_archive/` exists and the map says never read it; `_examples/` is read only on request

**Factory**
- [ ] Every `{{FILL}}` maps to a questionnaire question
- [ ] Researched drafts are labelled "to confirm"; prices and codes are never assumed
- [ ] Links, prices and codes live in exactly one file
- [ ] Guardrails come from the operator's own stated values
- [ ] Platform specs are dated, and unofficial figures are labelled
- [ ] `learnings.md` starts with explicit, testable hypotheses

**Gates and learning**
- [ ] Gates sit where judgement changes the result (early definition, main draft, final review)
- [ ] Each gate: re-read the file, log `edited=y/n`, wait for an explicit go
- [ ] The final review can only be approved by the person
- [ ] A learn/promote stage exists, with ≤ 2 proposals per cycle, applied only after approval
- [ ] Repeated output edits route to the source file (the edit-source principle)

**Tools**
- [ ] `doctor.py` gives PASS/FAIL/WARN with fix pointers
- [ ] `new_<run>.py`, `ingest.py`, and one tool per mechanical stage
- [ ] Each AI → script hand-off file has a schema doc
- [ ] Outputs are versioned, never overwritten; there is a human-readable report with warnings
- [ ] Errors show the failing command plus the last 20 lines

**Onboarding**
- [ ] Stage 00 runs in parts, with stops, and explains before it installs
- [ ] The test drive runs a tiny real input through every mechanical stage
- [ ] START-HERE has the 30-second version, a 4-level path with "done when", the gates that matter, and troubleshooting

**Verification**
- [ ] Ran end-to-end on synthetic inputs in a temp copy
- [ ] Looked at the actual output (frames, file, rendered doc), not just the exit code
- [ ] Tested the warning path and versioning
- [ ] Untested parts are named in the README and the hand-off

**Release**
- [ ] README with a status line; `.gitignore` excludes the venv, raw inputs and heavy outputs
- [ ] Consent from anyone named before making it public; a de-branded engine is offered

## Review checklist (an existing pipeline, every month or so)
- [ ] Fresh-session test: a new chat can say what this is, what's in progress, and what's next
- [ ] Edit rates per stage: any middle stage edited on most runs → rewrite its contract
- [ ] Same fix made twice → moved into a contract or config?
- [ ] Facts duplicated across files? Collapse them to one home
- [ ] Swamp check: archive old runs and delete generated junk
- [ ] Specs re-checked against current platform docs
- [ ] Hypotheses in learnings: supported or killed?
- [ ] Unattended paths (schedules, automations) proven to fire on their own, not only when run by hand

## Anti-patterns
- ❌ **A monolithic prompt or skill** that does the whole job in one go. You can only fix it at the end, where fixes cost the most.
- ❌ **Loading the whole folder** "for context". The Inputs table is the contract.
- ❌ **Chat-only corrections.** If it isn't in a file, the next stage and the next run won't see it.
- ❌ **Patching one run** when the problem is the rule.
- ❌ **AI choosing between paths** mid-pipeline. The person chooses at a gate.
- ❌ **The AI approving its own gate**, or sending, posting or deleting.
- ❌ **Hand-written shell commands** where a tool exists. That's non-deterministic and hard to debug.
- ❌ **Copying prices or links** into several files.
- ❌ **Generic guardrails** that ignore the operator's actual values and brand.
- ❌ **Treating the paper's token numbers as proven.** Measure your own.
- ❌ **Building an app or harness before 3 real runs.**
- ❌ **"It works when I run it"** as evidence that a scheduled or unattended job works.
- ❌ **Calling it tested** when a dependency was never run.
