# 06_playback — show leadership where we landed, and get a decision

One job: leadership understands where we landed and why, and makes a clear decision on the direction.

The main output is a **short deck** that tells one story: **Data → Problem → Product → Opportunity**.
The answers to the eight questions are the **supporting document**. Leadership reads the deck. The
supporting document is there for anyone who asks "how do you know?".

## Inputs
- Reference (every run): `_shared/operating-principles.md`
- Reference (every run): `_shared/house-view.md`
- Reference (every run): `_shared/writing-style.md`
- Reference: `_shared/accelerator-brief.md` (the seven questions)
- Working (this run): `../05_pressure-test/output/pressure-test.md`
- Working (this run): `../04_make-tangible/output/artefact-notes.md`
- Working (this run): `../03_converge/output/direction.md`
- Working (this run): `../01_frame/output/frame.md`
- Evidence (this run, if `00_setup` kept any): `../00_setup/sources/evidence/` — check every number against its source here

## Rules
- **One idea per slide.** The headline is the claim, in one sentence. The body proves it. If a slide
  needs to be explained, it has too much on it.
- **Every number has a source** in the slide footer: where it came from and the date. No number from a
  query marked superseded or "re-check" in `00_setup/sources/`.
- **Say what the numbers can't prove.** Correlation is labelled as correlation, once, on the slide
  that uses it. An estimate is labelled "Illustrative" and shows how it was built in the notes.
- **No question-by-question walkthrough.** The eight answers are the supporting document, not the
  running order.
- **Detail goes in speaker notes**, not on the slide.
- **The session ends in a file, not a feeling.** The decision is written into the log before the room
  empties.

## Process

### 1. Write the supporting document first
`output/playback.md`: a sharp answer to each of the eight questions. This is where the thinking is
checked. The deck is cut from it.
1. What problem did you ultimately decide you are solving? *(one sentence)*
2. What informed your thinking? *(evidence, not activity)*
3. What alternatives did you seriously consider? *(and why each was killed)*
4. What direction are you recommending, and why? *(trade-off stated)*
5. Show us the proposed experience. *(the three frames)*
6. What assumptions or risks remain? *(classified, not hidden)*
7. What now needs working through with Engineering?
8. What does this domain look like in 12 months? *(draft here; `08` builds it properly)*

Also in `playback.md`: the decision requested, the "if you say no" answer, and the questions we expect.

### 2. Write the one-line story
One or two sentences that hold the whole deck: what happens today, why it matters, what we want
instead. If you can't write it, the deck isn't ready.

### 3. Write the deck content
`output/deck.md`: one block per slide, each with **headline**, **body** (numbers or 3–4 short
points), **footer source** and **speaker notes**. Use this structure:

| # | Slide | Content | From the answers |
|---|---|---|---|
| 1 | Cover | Run name, date | — |
| 2 | The story | The one-line story, plus the 4 parts: Data, Problem, Product, Opportunity | Q1 |
| 3 | Data | The headline finding, then 3–4 big numbers, each with one line of meaning | Q2 |
| 4–6 | Problem | Who the customer is and what they actually want; the points of friction (3–4 cards); what the friction costs | Q1, Q2 |
| 7 | Product | The moves we'll make, in order. For each: what it is, and why (with evidence) | Q4, Q5 |
| 8–9 | Opportunity | The value of fixing it: what changes per customer, then the size across the base. Illustrative estimates are labelled | Q2, Q8 |
| 10 | What we still need to prove | Table: gap, why it matters, next step | Q6, Q7 |
| 11 | Decision requested | What we're asking for, the trade-off, and what happens if the answer is no | Decision |

Keep it to about 10–12 slides. Extra slides (alternatives, the storyboard, the 12-month view) go after
the decision slide as an appendix, only if they earn it.

### 4. Build the deck and save it into `output/`
1. Build `deck.md` as a Claude Slides artifact. Record its link in `output/deck-link.md`.
   Use the colours and fonts of the instance's deck style, `deck-style.md` in `_shared/`, if that
   file exists; otherwise those of `_shared/report-design-system.md`. On each content slide, an eyebrow
   names the part number and name (`1 · Data`).
2. When the deck is final, save its source into `output/deck/`: `deck.json` and `slides/<id>.html`,
   exactly as the artifact holds them (Artifact `read` of `project/deck.json` and each
   `project/slides/<id>.html`).
3. From this stage folder, build the deck page:
   `node tools/build-slides-deck.mjs output/deck output/playback-deck.html`
   The script lives in `tools/`, which comes with the template, so this works wherever the run folder
   is. Fonts: for each face in `deck.json` (e.g. `heading`, `body`), a `<face>.woff2` in
   `output/deck/fonts/`, `tools/fonts/` or the workspace's `_shared/fonts/` is embedded, first found
   wins; any other face links to Google Fonts. Needs Node, nothing else.
4. If the deck changes after this, change it in the artifact, then repeat steps 2–3. The artifact is
   where people edit; `output/` is the record.

### 5. Rehearse
Walk the deck without the notes. If a slide needs more than 30 seconds of explanation, cut it or split it.

## Interrogate before the session
- What question are you hoping they don't ask? Put the answer in the notes of the slide it lands on.
- Where are you showing activity as evidence?
- Which number would break the story if it were wrong? Check it again.
- If they decide in three minutes, what did the other 40 add?

## Outputs
- `playback-deck.html` → `output/` — **the main output.** The deck, one file, works offline. Arrow keys to move, N for speaker notes. Print it if someone needs a PDF
- `deck/` → `output/` — the deck source (`deck.json`, `slides/`), to rebuild or re-publish
- `deck-link.md` → `output/` — link to the Slides artifact, where the deck is edited
- `deck.md` → `output/` — slide-by-slide content, sources and notes (optional once the deck exists)
- `playback.md` → `output/` — the supporting document: the eight answers, the decision requested, expected questions
- After the session: the decision made and conditions attached, appended to `_shared/decision-log.md`

## Check
`playback.md` tells the one-line story (problem and what we will do about it) and the decision is written into the log.

## Human check
Say the one-line story out loud to someone outside the run. If they can't say back the problem and
what we'll do about it, fix the story before the slides. Write the decision into the log before
leaving the room.
