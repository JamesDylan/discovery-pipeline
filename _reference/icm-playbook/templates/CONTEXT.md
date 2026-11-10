# Routing — what stage handles what
<!-- Layer 1. Target ≤ 400 words. Answers "where do I go?" -->

| The person says… | Go to | Needs first |
|---|---|---|
| "Set me up" / first time / `{{FILL}}` present | `setup/00_setup/` | — |
| "<start-of-pipeline ask>" | `stages/01_<name>/` | Setup done |
| "Let's do #N" | `tools/new_<run>.py`, then `stages/02_<name>/` | A backlog item |
| … one row per stage … | | |
| "Here's how it went" / weekly | `stages/NN_learn/` | Results |
| "What's next?" / "where am I?" | Read the run's `STATUS.md` and answer | — |
| "Show me an example" | `_examples/` | — |
| "Change how X works" | Edit the right `_config/` or `shared/` file and name it. Never patch just one run | — |

## Shared resources (Layer 3)
- `_config/`: <list>
- `shared/`: <list>

## Flow
```
01 ─► 02 ─► 03 ─► … ─► NN learn
 gate  gate  gate          │
 └──── learnings feed back into _config/ and shared/ ─┘
```
The person makes every branching decision at a gate.
