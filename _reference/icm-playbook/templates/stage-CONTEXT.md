# Stage NN — <Name>
<!-- Layer 2. Target 200–500 tokens. Answers "what do I do?" -->
**Job:** <one sentence: what this stage turns into what>

## Inputs
| Layer | File | Section | Why |
|---|---|---|---|
| 4 | `<runs>/<slug>/<prev_stage>/<file>` | all | The thing to work on |
| 3 | `_config/<file>.md` | <section> | Constraint |
| 3 | `shared/<file>.md` | <row/section only> | Pattern |
| 3 | `stages/NN_<name>/references/<file>` | all | Stage-only reference (schema, vocabulary) |

## Process
1. <step>
2. <step>
3. <self-check against the brief/contract before showing the person>

## Outputs
- `<runs>/<slug>/NN_<name>/<file>`
- `STATUS.md`: tick NN, plus one line on what changed

## Gate ⛔   <!-- or: "None — continue to NN+1" for script stages -->
Show <what>. Ask "<the one question that matters>". The person edits the file or replies.
When they say go: re-read the file, then set `edited=y/n` for this stage in STATUS.md.
**Learning note:** "<one line that teaches a principle>"

<!-- Optional (from the paper's future work):
## Verify
Trace each <output element> back to <upstream file>; flag mismatches (e.g. timing, revised wording).
-->
