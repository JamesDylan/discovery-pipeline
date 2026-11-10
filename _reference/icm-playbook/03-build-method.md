# 03 — Build method (step by step)

This is the process used to build the short-form video pipeline, made generic. Expect about one focused session for a v0.1 workspace, then 3+ real runs before anything gets built on top of it.

## Phase 1 — Gather the method and prior work (research first, before any output format)
1. **Check your own notes first.** Look at earlier pipelines, vault notes and memory. In this build, the vault held important rules from earlier ICM work: a 00_baseline stage, a 99_promote stage, edit-rate measurement, and "don't add AI-chosen branching".
2. **Re-read the paper with a narrow focus.** Use a subagent with an explicit return format so the long PDF stays out of your main context. Ask for:
   - the architecture, quoted
   - every principle
   - anything specific to your domain, quoted
   - limitations and evaluation
   - onboarding guidance
   - gaps, marked clearly
3. **Read the course** for practical habits (see `02-clief-notes-patterns.md`). Read the lesson that matches your domain, plus Foundation Module 3.
4. **Search the community** for your domain (e.g. "short form video", "instagram", "pipeline"). Threads where people solved a real problem beat showcase posts.

**Practical notes on reading Skool with a browser agent:**
- The user logs in once; the session persists in the built-in browser.
- Clicking a course tile may not navigate. Read the anchor hrefs with JS instead: `[...document.querySelectorAll('a')].map(a=>a.href).filter(h=>h.includes('/classroom/'))`.
- Lessons are `…/classroom/<courseId>?md=<lessonId>`. Expand a module, then collect lesson links and titles in one JS call.
- Batch `navigate` + `get_page_text` for 3–4 lessons per call.
- Search is at `/<community>/-/search?q=<terms>`.
- Comments only load after clicking "N comments". Long comments are cut off; click every "See more" with JS, then read.
- Premium or VIP content is locked. Note this as a gap and don't work around it.

## Phase 2 — Understand the operator and the domain
5. **Research the person or team who will run the pipeline:** their voice, offers, audience, constraints, and **stated values**. In the video build, the creator had publicly rejected generative-AI shortcuts and trend-chasing. That one fact set a guardrail and changed the architecture (real footage only).
6. **Research the platform's current specs.** Search; don't rely on memory. Specs change, and many sources contradict each other. Record a "last checked" date and mark community guidance as unofficial.

## Phase 3 — Ask only the decisions that change the architecture
7. Ask 2–4 multiple-choice questions, **after** the research, so each option can name a real trade-off. The three that mattered here:
   - **Input source:** what does the raw material come from? (e.g. real footage / real + graphics / generated)
   - **Who does the mechanical step?** The human using a tool, or a script (e.g. the person edits in an editor vs ffmpeg auto-edits)
   - **Runtime and skill level:** which app (Claude desktop/Cowork, Claude Code, Codex) and how technical the person is. If unknown, support all of them: `CLAUDE.md` plus an `AGENTS.md` that points to it.
   - Put the recommended option first, and say why.

## Phase 4 — Map the stages on paper
8. Fill in this table before creating any folders:

| # | Stage | One output file | Who/what does it | Check | Gate? |
|---|---|---|---|---|---|
| 01 | … | … | AI / script / human | what "ready" means | ⛔ yes / no |

Rules for mapping:
- **Gates go where judgement changes the result**, typically at the brief, the creative draft and the final review. Script stages (transcribe, render) get no gate.
- **Human-only stages are allowed** (e.g. "the person films"). In those, the AI checks the result in and validates it.
- A stage producing several files is fine if they form one deliverable (`script.md` + `prompter.txt`).
- **Fan-out:** an ideas stage produces many candidates into a backlog. Choosing one starts a run. Keep the backlog at the workspace level, not inside a run.
- **Always end with a learn/promote stage.** Results become proposed edits to the factory, applied only after a person approves them.
- **Add a setup stage 00** if the person is non-technical or the factory needs configuring.

## Phase 5 — Scaffold
9. Create this structure (see `templates/`):
```
<workspace>/
  CLAUDE.md  AGENTS.md  CONTEXT.md  START-HERE.md  README.md  .gitignore
  setup/00_setup/CONTEXT.md  setup/questionnaire.md  setup/install.md
  _config/      (L3: per-operator factory, filled at setup)
  shared/       (L3: domain knowledge; grows via the learn stage)
  stages/NN_name/CONTEXT.md  (+ references/ for stage-only L3)
  ideas/ or inbox/           (workspace-level L4: backlog, runs, reviews)
  <runs>/<date_slug>/NN_stage/  + STATUS.md   (L4: the product)
  assets/inbox/ …            (raw inputs)
  tools/        (scripts: doctor, new_run, ingest, mechanical steps)
  _examples/    (worked example; read only on request)
  _archive/     (never read)
```
**The one change from the paper's tree:** run outputs go in `<runs>/<slug>/NN_stage/`, not `stages/NN/output/`. Stage folders stay pure factory, and each run is self-contained, can be archived, and has its own STATUS. (This agrees with the vault's Move 9a decision: factory in pipelines/, product in runs/.)

## Phase 6 — Write the layers, top down
10. **L0 `CLAUDE.md`** (≤ ~600 words):
    - what the workspace is
    - a first-run check (`{{FILL}}` present → go to setup)
    - a folder map table: path · layer · what it is · changes per run?
    - 8–10 numbered working rules (see the template)
11. **L1 `CONTEXT.md`:**
    - a routing table: "user says…" → stage → prerequisite
    - a list of shared resources
    - an ASCII flow showing the gates
    - "Change how X works" routes to the source file, never a one-run patch
12. **L3 `_config/`** files, one per concern: brand/identity, offers (the **only** home for links, prices and codes), audience, voice, visual or format style, guardrails, preferences.
    - Use `{{FILL — Qn.n}}` markers that map to questionnaire questions.
    - **Pre-seed drafts from research, marked "Dave to confirm".** Never assume prices or codes.
13. **L3 `shared/`:** platform specs (dated), a format library (reusable shapes), hook or opening patterns, a CTA library (pointing to offers, never copying them), `learnings.md` (written only by the learn stage) with explicit hypotheses.
14. **L2 stage contracts** (200–500 tokens each). Every contract has:
    - **Job** (one sentence)
    - an **Inputs table** (Layer · exact file · *which section* · why)
    - **Process** (numbered)
    - **Outputs** (exact paths + a STATUS tick)
    - a **Gate** (what to show, what to ask, the edited=y/n log)
    - a **Learning note** (one line, for the learner)

## Phase 7 — Tools (the steady parts as code)
15. Always include:
    - `doctor.py`: PASS/FAIL/WARN per dependency, with the fix pointer
    - `new_<run>.py`: creates the run folder, a STATUS checklist, and an edits log; can seed from a backlog row
    - `ingest.py`: moves raw inputs from the inbox, renames them (A, B, C…), and writes a probe report with warnings
    - one tool per mechanical stage
    - shared helpers in `_common.py`: path resolution, run-with-error-tail, config reading with safe defaults, STATUS tick
16. Tool rules:
    - Plain CLI with one argument (the run slug).
    - Errors print the failing command plus the last 20 lines of output.
    - Never overwrite: version the outputs (`reel_v1`, `v2`…) and copy the latest to a stable name.
    - Write a human-readable report (`render-report.md`) that includes warnings.
    - Read settings from `_config/` with defaults, so a half-configured workspace still runs.
    - Use a machine-readable hand-off file between the AI stage and the script stage (e.g. `cut.json`), with a **schema doc in that stage's `references/`**.

## Phase 8 — Setup stage and learning path
17. **Stage 00** is a conversation in parts, with a ⛔ stop after each:
    - A. Orient
    - B. Tools: run the doctor, explain each fix, install only after a yes
    - C. Factory: questionnaire, one section at a time, "keep, change or delete?" for each draft
    - D. Test drive: one tiny real input through every mechanical stage with the gates off
    - E. Close: set `setup_complete`, level 1, and give the next command
18. **START-HERE.md** for the person:
    - the 30-second version
    - a 4-level learning path (Passenger → Editor → Director → Owner), each with a "done when"
    - the 3 gates that matter most
    - a folder cheat sheet
    - "if something goes wrong"
    Store the level in `_config/preferences.md` so the agent adjusts how much it explains.
19. Put a worked example in `_examples/`, labelled as illustrative.

## Phase 9 — Test before shipping
20. Copy the workspace to a temp folder. Make synthetic inputs (for video: `ffmpeg -f lavfi testsrc`/`sine`, a coloured PNG). Run doctor → new_run → ingest → (hand-written intermediate file) → mechanical stage.
21. **Look at the output yourself.** For video, tile 4 frames into one image and view it. Check the captions, overlays, safe zones, end card and loudness numbers.
22. Test a second path: seed from the backlog, version increments, the warning path (e.g. no transcript).
23. **Write down what you couldn't test** (e.g. a dependency that wouldn't install in the sandbox) in the README and the hand-off message. Don't imply full coverage.

## Phase 10 — Package and hand off
24. Add a README (what it is, the entry points, status including what's untested) and a `.gitignore` (venv, raw inputs, renders). Zip it.
25. Publishing: confirm the **consent of anyone named in `_config/`** before going public. Offer a de-branded engine copy, with the person's details in a private file.
26. **Don't build a harness or app until about 3 real runs are done** (see `04-design-decisions.md`).
