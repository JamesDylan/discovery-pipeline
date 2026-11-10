# <Workspace name> — workspace map
<!-- Layer 0. Target ≤ 600 words. Answers "where am I?" -->

This folder is a <what it produces> pipeline for <operator>. Each run produces <one deliverable> whose job is <outcome>.
It follows the ICM method. Numbered folders are stages, each stage has a `CONTEXT.md` contract, and work moves between stages as plain files a person can edit.

## First run?
If `_config/<key file>.md` still contains `{{FILL}}`, setup isn't done. Read `setup/00_setup/CONTEXT.md` and follow it. Do nothing else first.

## Folder map
| Path | Layer | What it is | Changes per run? |
|---|---|---|---|
| `CLAUDE.md` | 0 | This map | No |
| `CONTEXT.md` | 1 | Routing | No |
| `stages/NN_name/CONTEXT.md` | 2 | Stage contracts | No |
| `_config/` | 3 | Operator's factory settings (set in Stage 0) | No |
| `shared/` | 3 | Domain knowledge, specs, patterns, learnings | Slowly |
| `<backlog>/` | 4 | Workspace-level candidates and reviews | Yes |
| `<runs>/<slug>/` | 4 | One folder per run, one subfolder per stage | Yes |
| `assets/` | 4 | Raw inputs (`inbox/`) and reusable media | Yes |
| `tools/` | — | Scripts, no AI | No |
| `_examples/` | — | Worked example. Read only when asked | — |
| `_archive/` | — | Retired work. Never read | — |

## Working rules
1. **One stage at a time.** Load only the files in that stage's Inputs table.
2. **Stop at every gate.** Show the output, wait for "go", then re-read the file (it may have been edited) and log `edited=y/n` in STATUS.
3. **The current run** is the one the person names. Otherwise use the newest, and say which you picked.
4. **Update `<runs>/<slug>/STATUS.md`** after each stage.
5. **Scripts do the mechanical work.** Use `tools/`; don't hand-write commands a tool already covers.
6. **Never send, post or delete** on the person's behalf.
7. **Guardrails** in `_config/guardrails.md` are non-negotiable.
8. **One home for every fact.** Links, prices and codes live only in `_config/offers.md` (or the equivalent).
9. **Fix the rule, not just the run.** If the same correction appears twice, propose an edit to the source file.
10. **Teach while working** when `learning_mode: on`: add a two-line note at each gate.
