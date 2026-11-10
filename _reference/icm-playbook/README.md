# ICM Pipeline Playbook

> **In this repo, `AUTHORING.md` is the rulebook.** This playbook is background reference: the ICM paper, the Clief Notes course, and a worked non-discovery case study. It is **not engine-owned**: it isn't in `engine.manifest` and `pull-engine.sh` doesn't copy it to instances. Where the two differ, follow `AUTHORING.md` for pipelines in this repo:
>
> | Topic | AUTHORING.md (this repo) | Playbook (standalone workspaces) |
> |---|---|---|
> | Where run output lives | `output/` per stage; a file present = done; no status tracker | `<runs>/<slug>/NN_stage/` plus `STATUS.md` with an edits log |
> | Human check section | `## Human check`: exactly one falsifiable test | `## Gate`: show, ask, log `edited=y/n` |
> | Inputs | `Reference:` / `Working:` labels plus a **Do NOT load** line | Inputs table with a Layer column |
> | Proving it | `./eval`, rubrics, fixtures, walk test | Synthetic end-to-end test plus a visual check |
>
> Ideas worth considering for `AUTHORING.md`: a setup Stage 00 with a test drive, operator learning levels, a learn/promote stage, and stage-level `edited=y/n` logging.

A reference for building folder-as-agent pipelines with Jake Van Clief's **Interpretable Context Methodology (ICM)**. It draws on three sources: the ICM paper, the Clief Notes Skool course, and a real build (a short-form video pipeline, Nov 2026).

Agents can read it as well as people. Point an AI at this folder and ask it to "build a new pipeline for X using the playbook".

## Files
| File | Use it when |
|---|---|
| `01-icm-principles.md` | You need the theory: the layers, the 5 principles, the evidence, where ICM doesn't fit |
| `02-clief-notes-patterns.md` | You want the practical habits taught in the Skool course and community |
| `03-build-method.md` | You're starting a new pipeline. This is the step-by-step process, including the research and question phase |
| `04-design-decisions.md` | You're choosing between options (where the product lives, script vs AI, gates, learning loop, harness or app) |
| `05-checklists.md` | Before you ship, and when you review an existing pipeline. Includes anti-patterns |
| `06-case-study-short-form-video.md` | You want a worked example: what was delivered, how it was tested, what's still unproven |
| `templates/` | Copy-paste skeletons: CLAUDE.md, routing CONTEXT.md, stage contract, setup stage, questionnaire, config file, STATUS.md, learn stage, START-HERE learning path, a tool skeleton |

## The one-paragraph version
A pipeline is a folder. Numbered subfolders are stages, and each stage has a `CONTEXT.md` contract: **Inputs** (exact files), **Process**, **Outputs** (exact files), and a **Gate**. Stable rules live in `_config/` and `shared/` (the factory). Each run's work lives in its own run folder (the product). Scripts do anything deterministic. A person reviews the output at the gates where judgement changes the result, and edits files directly rather than chatting. A final **learn/promote** stage turns repeated edits and real-world results into changes to the factory. Configure the factory once, then run it many times.
