# Writing style

One home for how every output is written: one-pagers, PCBs, PRDs, direction and vision files. Every stage loads it. Change the wording here and every pipeline follows.

## Rules
1. **Write the outcome, not the mechanism.** Say what the traveler, admin or PM can do or has. Do not say what the system stores, checks or counts. Use a technical word only when the reader needs it. Acceptance criteria and check notes are the exception: they may name their instrument and test data.
2. **Evidence shows cost to the reader.** Say what the problem costs them, then give the number and its source. Do not describe how we found it.
3. **Simple English.** One idea per sentence, active voice. One term for one meaning. No idiom or metaphor.
4. **Short.** Bullets over paragraphs. Link detail, do not paste it.
5. **No hard wraps**. No line breaks mid-sentence.
6. **Say what you do not know.** Write `Gap:` and what is missing. Never fill it with a guess. In a PRD, record unknowns the way `prd-principles.md` sets instead.

## Example
- Not: "Sampled facts that match their source: 90%."
- Write: "PMs have up-to-date context and metrics, shared across the team."
- Not: "Project X: LOG about 150 KB, STATE last verified in August."
- Write: "Project X needs refreshing. Its LOG is too big and STATE is out of date."

## Where it applies
The reader-facing sections: Summary, Why, Success, Key requirements, Risks, any document a reader needs to read or review. Working notes and code spans may use internal names.
