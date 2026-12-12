# 03_converge — make the call

One job: one direction, with the trade-off owned rather than hidden.

## Inputs
- Reference (every run): `_shared/operating-principles.md`
- Reference (every run): `_shared/house-view.md`
- Reference (every run): `_shared/writing-style.md`
- Reference: `_shared/vision-principles.md`
- Working (this run): `../02_explore/output/options.md`
- Working (this run): `../01_frame/output/frame.md`
- Working (this run): `../CLAUDE.md` — run identity **and any run-specific note on this stage**
- **Do NOT load:** `../04_make-tangible/` onward.

## Process
1. **Score against the brief's criteria** — customer value · simplicity · business outcome ·
   speed to value · known constraints. Scores are a conversation tool. If the highest-scoring
   option isn't chosen, that's fine — state the reason.
2. **Eliminate, don't select.** Why is each rejected option rejected? An option that cannot be
   cleanly killed is still live, and the convergence is false.
3. **Say the trade-off out loud.** Complete these:
   - "We are choosing X, which means we accept worse ______."
   - "This is right *if* ______ is true."
   - "We reverse this if ______."
4. **Check against the 12-month horizon.** Does this open options in a year or close them? Step on
   a path, or local optimum? If we shipped only this, would the vision still hold? An option that
   wins on three-day criteria but strands the domain is the wrong option — say so.

## Blind spots to call out
- **False consensus** — agreement because nobody wanted to spend the time disagreeing
- **Anchoring** — the chosen option is simply the most-discussed one
- **Scoring to justify** — criteria weighted after the answer was known
- **Dodging the hard option** because engineering "probably won't like it" — that is `07`'s call, not this stage's

## Outputs
- `direction.md` → `output/` — chosen direction, why, what was rejected and why, the trade-off
  stated plainly, reversal conditions
- Append the call to `_shared/decision-log.md`

## Check
`direction.md` names one direction and states its trade-off in a sentence that costs something.

## Human check
Read the trade-off sentence to someone who wasn't in the room. If they don't wince slightly, it
isn't a real trade-off.
