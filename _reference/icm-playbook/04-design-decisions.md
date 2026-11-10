# 04 — Design decisions and their reasoning

## Where does the product live?
| Option | Pros | Cons | Use when |
|---|---|---|---|
| `stages/NN/output/` (the paper) | Simple, and the same as the paper | One run at a time; outputs mix with the factory | Single-shot pipelines (one deck, one report) |
| **`<runs>/<slug>/NN_stage/`** (used here) | Many runs side by side; easy to archive; per-run STATUS | Contracts must say "the current run" | Repeated production (videos, PRDs, weekly reports) |

Rule: **"the current run" = the one the person names; otherwise the newest, and say which you picked.**

## AI, script or human for each stage?
- **Script:** anything that runs the same way every time (transcribe, cut, render, fetch, format, move, check). Cheap to re-run; no gate.
- **AI:** judgement over text (ideas, briefs, drafts, choosing takes, publish copy, analysis).
- **Human:** taste and anything the AI must never do (filming, approving, posting, sending, deleting).
- **The AI → script hand-off goes through a structured file with a schema** (e.g. `cut.json`). The person can tweak the numbers directly. That's the "edit surface" principle applied to machines.

## Gates
- Put gates where judgement changes the result: the earliest creative definition (brief), the main draft (script), and the final artefact (review). The paper's U-shaped edit data agrees: the first and last stages get the most edits.
- **Enforcement, weakest to strongest:** a rule in the map → app permission/plan mode → hooks → a harness/app that won't advance without Approve.
- At every gate, **re-read the file** before continuing (the person may have edited it), and log `edited=y/n` in STATUS.
- **Never let the AI mark a gate approved.** Only the person's words ("approved") end a review stage.
- Gates can be switched off for a test drive (`gates: off` in preferences).

## The factory/product split in practice
- `_config/` = per-operator facts (brand, offers, voice, audience, style, guardrails, preferences).
- `shared/` = domain knowledge that improves over time (specs, formats, patterns, learnings).
- **One home for every fact:** links, prices and codes appear in exactly one file. Every other file points to it.
- **Stage-local references** (`stages/NN/references/`) hold things only that stage needs: a schema, a vocabulary list.

## The learning loop (promote stage)
Without it, runs never teach the factory (the gap ICM has on its own). The learn stage:
1. Collects results (metrics the person pastes in) and the edit logs from STATUS files.
2. Finds **one** pattern seen in two or more runs. One run is an anecdote.
3. Checks the explicit hypotheses in `learnings.md`.
4. **Edit-rate check:** a middle stage the person edits on most runs has a weak contract. Fix the contract.
5. Proposes **at most 2** specific edits to named files. Apply only after approval.
6. Measures what matters to the business (e.g. saves, link taps, signups), not vanity numbers.

Run outputs are not canonical until they're promoted.

## Teaching a non-technical operator
- The levels are a progression of *where they edit*: nothing (Passenger) → outputs (Editor) → contracts and config (Director) → formats and the learning loop (Owner).
- Add a one-line "Learning note" per gate while `learning_mode: on`.
- Teach these principles in plain words, repeatedly:
  - "Edit the file, not the chat."
  - "A fix here costs 10 seconds; after production it costs a redo."
  - "Editing the output fixes this run; editing the source fixes every run."
- Make sure they've seen every stage work once (the test drive) before the first real run.

## Guardrails
- Derive them from the operator's **stated values**, not generic safety lists. A guardrail breach should cost more than any gain the pipeline brings.
- Always include:
  - Every fact has a source, and anything unsourced is flagged.
  - Links, prices and codes come only from the offers file, and TBD values are never mentioned.
  - The AI never sends, posts or deletes.
  - No third-party material without written clearance.

## Harness or app?
| Option | Effort | When |
|---|---|---|
| Folder + Claude desktop/Code/Codex | 0 | **Default.** Until the contracts are proven |
| Launcher (Dock icon that opens the folder) | ~1 hour | Rarely worth it; doesn't enforce gates |
| Local web UI + Python engine wrapped as a `.app` | MVP 3–4 days; polished ~1 week | After ~3 real runs, when gates need enforcing or the operator dislikes chat |
| Fully bundled, signed and notarised app | +3–5 days, plus a $99/yr Apple account | Only after a month of weekly use |
| Native (Swift/Electron) | 3–6 weeks | Almost never for a single user |

Harness design, when you do build one:
- The engine reads each stage's Inputs table and loads only those files.
- It calls the model for AI stages (the plain Messages API is enough; Agent SDK only if you need free-form tool use) and runs `tools/` for script stages.
- The UI is a stage rail, a file editor beside a preview, Approve/Redo buttons, a review player with timestamped notes, a setup wizard, and an "Ask" panel.
- **Auth:** the operator's own API key. Don't rely on consumer subscription login in a home-built app.

**Rule: don't build a harness for unproven contracts.** The operator's consistency (e.g. filming every week) is usually the bottleneck, not the UI.

## Distribution
- Zip for a one-off handover; a Git repo for ongoing changes.
- Public repos: check consent for anyone named. Prefer splitting **engine** (public, de-branded) from **instance** (private `_config/`). This is the same split as `discovery-pipeline` (engine) vs a Serko instance.
- Tag versions (`v0.1`). The status line in the README must name anything untested.
