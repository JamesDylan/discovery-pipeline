# Run: <PROBLEM SPACE NAME>

Pipeline workspace. Fill this header when instantiating the run.

## Identity
- **Pipeline:** discovery
- **Upstream:** none
- **Problem space:** <one line>
- **Sphere of influence:** <which part of the product this run owns a point of view over — defines the boundary of the 08 vision claim>
- **Pair:** Product — <name> · Design — <name>
- **Owner of the 12-month view:** <name — not the workspace owner by default>

## Questions in scope
1.
2.
3.

## Anything else the agent should know?

> Optional. `new` asks this once; delete the heading if there is nothing to say. Four stage
> contracts (`02_explore`, `03_converge`, `04_make-tangible`, `05_pressure-test`) read it.

**`02_explore` — where to look for analogues.** <which adjacent domains, and which option the pair must be forced to generate>

**`05_pressure-test` — the mess that matters here.** <the specific edge cases and exposures for this problem space>

## Route
`Pipeline` names the method this run copies (`_templates/discovery/`). `Upstream` answers "does this build on earlier work?": a
workspace-relative path to another run's output, or `none`.

Read `CONTEXT.md` for the pipeline and the stage table. Then open the stage folder you are working
and read its `CONTEXT.md`. Load `_shared/operating-principles.md`, `_shared/house-view.md` and `_shared/writing-style.md`
always; load nothing else unless the stage contract's Inputs list names it.
