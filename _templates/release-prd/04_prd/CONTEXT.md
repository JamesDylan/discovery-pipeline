# 04_prd — write the release PRD

One job: turn the problem and the scope into the release PRD. Assert nothing that `02` and `03` did
not decide.

## Inputs
- Reference (every run): `_shared/operating-principles.md`
- Reference (every run): `_shared/house-view.md`
- Reference (every run): `_shared/writing-style.md`
- Reference: `_shared/prd-principles.md`
- Reference: `_shared/prd-template.md`
- Working (this run): `../01_synthesis/output/synthesis.md`
- Working (this run): `../02_problem/output/problem.md`
- Working (this run): `../03_scope/output/scope.md`
- Working (this run): `../CLAUDE.md` — run identity
- **Do NOT load:** `../00_intake/`, `../05_review/`.

## Process
1. Write the PRD in the shape `prd-template.md` sets, top to bottom, following the writing rules in
   `prd-principles.md`. Every place the release changes behaviour is Today against Proposed.
2. Point at each candidate feature by ID and slug (`F2 \`saved-filters\``). Do not specify features
   here; that is each feature PRD's job.
3. If writing exposes a gap in the problem or the scope, stop and say which stage to revisit.
4. Check before handing over, for each part `prd-template.md` has:
   - every set referred to by count is one table with IDs, and each row names the requirement that
     checks it;
   - every requirement has a `Check:` in Notes, or a reason it needs none;
   - every open point has a `(Qn)`, and every open question is pointed to;
   - every flow that changes behaviour has a lead ending in **Who:**, a diagram, a key difference
     line and a step table;
   - every Mermaid diagram renders without text crossing lines or borders;
   - no em dashes, no `Unresolved (see ...)`, no section numbers used as references.
5. A revision edits only the section that changed. Never rewrite the whole file.
6. Run `./digest <run>` from the workspace root, after writing and after every revision. It is free
   and makes the digest the feature runs read.
7. Write one feature intake per candidate feature in `scope.md`, to
   `output/feature-intakes/<slug>.md`, using the slug `scope.md` gives. About 200 words: a
   `# <feature ID> <feature name>` title, with the ID the digest's Features section gives it
   (e.g. `# F2 Create a Group`), then these headings in this order:
   - **Feature:** one sentence: who can do what, that they cannot do today.
   - **Release:** this release's name and PRD ID.
   - **Binding upstream decisions:** requirement IDs (`REQ-4`), Key Flow numbers (`flow 3`) and
     question IDs, from `prd-digest.md`. IDs only; never copy their text.
   - **Screens it owns:** from the Screens table, or "None".
   - **Open questions:** the parent's question IDs this feature must close, then any question only
     this feature has.
   - **Sources and constraints:** anything else the feature run needs, or "None known".

   A revision that changes an ID or a flow number a feature intake cites also edits that intake.

## Outputs
- `prd.md` → `output/` — the release PRD
- `prd-digest.md` → `output/` — written by `./digest`, never by hand. One line per ID; feature
  runs read it instead of `prd.md`
- `feature-intakes/<slug>.md` → `output/` — one per candidate feature. `new feature-prd <slug>`
  copies it into the feature run as its `00_intake` output

## Check
`prd.md` alone lets an engineer say what ships in this release and what does not.

## Human check
An engineer reads only `prd.md` and can say what ships in this release and what does not.
