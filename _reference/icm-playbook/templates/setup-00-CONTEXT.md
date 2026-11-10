# Stage 00 — Setup (run once; any part can be re-run)
**Job:** Get the machine ready, configure the factory, and run one tiny test through every mechanical stage, so the person has seen it all work before the first real run.
Work through it as a conversation. Explain each part in 1–2 plain sentences first. Stop at every ⛔.

## Inputs
| Layer | File | Why |
|---|---|---|
| 3 | `setup/questionnaire.md` | Questions, with researched drafts |
| 3 | `setup/install.md` | Per-OS install steps |
| 3 | `_config/*.md` | Templates (`{{FILL}}`) |
| — | `tools/doctor.py` | Health check |

## Process
**A — Orient.** Explain the workspace in ≤ 5 lines. Ask for the app and OS, and record them in preferences. ⛔
**B — Tools.** Run the doctor. For each FAIL, show the install step and get a yes before installing. Re-run until required items pass. ⛔
**C — Factory.** Go through the questionnaire one section at a time. Read each draft and ask "keep, change or delete?" Prices and codes must come from the person. Write the answers into `_config/`. Unknown → `TBD (asked <date>)`. Collect assets (logo, samples). ⛔ Show a summary table.
**D — Test drive.** Get one tiny real input from the person. Run `new_<run>.py "test-drive"` and every mechanical stage with gates off, narrating one line per stage. Show the result. ⛔
**E — Close.** Set `setup_complete: yes`, `level: 1`, `learning_mode: on`. Give the next command and point to START-HERE.

## Outputs
`_config/*` with no `{{FILL}}` left · `preferences.md` · a test run · `setup/setup-log.md`

## Check
Doctor all PASS · `grep -r "{{FILL}}" _config/` is empty · the person has seen the test output.
