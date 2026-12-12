# 01_frame — decide what problem is really being solved

One job: establish the problem, before any solving. Most time-boxed pushes fail here by accepting
the problem as handed over.

## Inputs
- Reference (every run): `_shared/operating-principles.md`
- Reference (every run): `_shared/house-view.md`
- Reference (every run): `_shared/writing-style.md`
- Reference: `_shared/product-context.md`
- Working (this run): `../00_setup/output/inventory.md`
- Working (this run): `../CLAUDE.md`
- **Do NOT load:** `../02_explore/` onward. No solutions in this stage.

## Stance
Adversarial but useful. The framing in the brief is a starting hypothesis, not a given.
This is the cheapest gate in the pipeline — correction here costs an hour, correction at `05` costs a day.

## Process
1. **The problem behind the problem.** What causes the stated problem? If you solved the stated
   problem perfectly and nothing improved, what would the real cause have been?
2. **Whose problem.** Who feels it, when, how often. Who must act for it to be solved, and what is
   in it for them. Who currently does the manual work, and do they want it gone?
3. **Separate the outcomes.** Customer outcome. Business outcome. Say where they are in tension.
4. **Evidence, both ways.** Strongest evidence this is real and material. Strongest evidence a
   sceptic would point to. Where the number actually came from.
5. **Assumptions.** List every one the framing rests on. Mark as **load-bearing** any where being
   wrong changes the direction materially. Note which `05_pressure-test` must test.
6. **The cut.** The one thing that, if solved, makes the rest easier or irrelevant. And what you
   are explicitly choosing not to solve.

## Blind spots to call out
- Solving for the admin persona because they're reachable, not because they matter most
- Treating a low conversion number as a UX problem when it is motivation, trust or timing
- Framing too broad to resolve in three days, or so narrow it yields a feature not a direction

## Outputs
- `frame.md` → `output/` — problem statement (one sentence), outcomes, evidence for and against,
  load-bearing assumptions, explicit out-of-scope

## Check
`frame.md` states the problem in one sentence that could be wrong, with load-bearing assumptions marked and an explicit out-of-scope.

## Human check
Read the problem statement aloud. If it could not be wrong, it says nothing — rewrite it.
