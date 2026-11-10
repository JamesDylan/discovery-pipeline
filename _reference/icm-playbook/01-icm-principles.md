# 01 — ICM principles (from the paper)

**Source:** Van Clief & McDermott, *Interpretable Context Methodology: Folder Structure as Agent Architecture*, arXiv:2603.16021 (v2, 18 Mar 2026), MIT licence. Repo: `github.com/RinDig/Interpretable-Context-Methodology-ICM`.

## Thesis
> "Numbered folders represent stages. Plain markdown files carry the prompts and context that tell a single AI agent what role to play at each step. Local scripts handle the mechanical work that does not need AI at all."

You don't need a multi-agent framework for sequential work. One agent plus a well-organised folder is enough:
- **The folder numbering** sets the order of stages.
- **The folder hierarchy** decides which context each stage sees.
- **Files on disk** hold the state.
- **Stages coordinate** because one stage's output is the next stage's input.

## The five layers
| Layer | File | Question it answers | Size | Kind |
|---|---|---|---|---|
| 0 | `CLAUDE.md` (or `AGENTS.md`) | Where am I? | ~800 tokens | Routing |
| 1 | Root `CONTEXT.md` | Where do I go? (task → stage) | ~300 tokens | Routing |
| 2 | Stage `CONTEXT.md` | What do I do? (Inputs / Process / Outputs) | 200–500 tokens | Routing |
| 3 | `_config/`, `shared/`, `references/` | What rules apply? | 500–2k tokens | **Factory**: stable, set once |
| 4 | `output/` or the run folder | What am I working with? | varies | **Product**: changes every run |

- Layers 0–2 together are about 1.3–1.6k tokens. A stage typically loads 2–8k tokens in total, against 30–50k for one big prompt. (These are the paper's estimates, not measurements.)
- **Layer 2 is the control point.** Its Inputs table names exactly which Layer 3 and Layer 4 files to load, and which sections of them.
- **Layer 3 vs Layer 4:** reference material is *"internalized as constraints"*; working artifacts are *"processed as input"*. Keep them in separate folders. Paper analogy: L3 = the recipe, L4 = the ingredients.
- A large reference set can have its own routing `CONTEXT.md`. That is Layer 1 applied again inside Layer 3.
- Not every stage reads every layer. A render stage may only need L0–2 plus one L4 file. *"No agent reads everything."*

## The paper's reference tree
```
workspace/
  CLAUDE.md            (L0)
  CONTEXT.md           (L1)
  stages/
    01_research/  CONTEXT.md (L2)  references/ (L3)  output/ (L4)
    02_script/    …
    03_production/…
  _config/             (L3)
  shared/              (L3)
  setup/questionnaire.md
```

## The five design principles
1. **One stage, one job.** *"A stage that fetches data does not also filter it."*
2. **Plain text as the interface.** Markdown and JSON only. No databases, no binary formats between stages.
3. **Layered context loading.** Load only what this stage needs. This prevents context bloat rather than compressing it after the fact.
4. **Every output is an edit surface.** A person can open, edit and save any output, and the next stage reads whatever was left there.
5. **Configure the factory, not the product.** Set brand, voice, style and structure once. Every run then reuses that configuration.

## Other rules in the paper
- Scripts do the mechanical work: fetching, moving files, formatting, sending.
- Tools and MCP access are scoped per stage.
- The workspace is Git-friendly. *"The workspace definition is the system."* Handing it over means copying a folder.
- **The edit-source principle:** *"Editing the output fixes this run. Editing the source fixes every future run."* If you keep making the same edit to outputs, that's a bug report against the contract.
- **The audit/verify idea:** late stages drift from earlier ones. In the video case, the animation timing drifted from the revised script. The fix was a trace-back audit file. The paper proposes a "Verify" section in each contract (future work).

## Evidence, read honestly
- **The U-shaped editing pattern** (30 of 33 practitioners): Stage 1 is edited ~92% of the time (creative judgement), middle stages ~30%, the final stage ~78% (closer to debugging). Middle stages hold up because they sit between well-defined anchors.
- All of the evidence is informal: 52 self-selected practitioners, self-reported, one model family (Claude Opus/Sonnet 4.6). **There is no controlled comparison** against monolithic prompts, wikis or RAG.
- Use your own per-stage cost and edit logs as the real evidence.

## Where ICM fits, and where it doesn't
- **Fits:** work that is *sequential, reviewable, repeatable*. Content production (most community use), decks, research, document pipelines.
- **Doesn't fit:** real-time multi-agent collaboration, high concurrency, and branching chosen by the AI mid-pipeline. In ICM a person chooses the branch at a gate (e.g. 3a vs 3b).
- **Missing by design:** automatic error recovery (re-run the stage), programmatic branching, concurrency, and built-in auth or API (use scripts or MCP instead).

## Non-technical users (from the paper)
- Non-coders changed stage behaviour by editing `CONTEXT.md`: tone, constraints, emphasis.
- 3 people with no coding background used the workspace-builder's questionnaire to make and run workspaces that produced 10-minute animated videos. (That's one small data point.)
- **The workspace-builder meta-pipeline:** discovery → stage mapping → scaffolding → questionnaire design → validation. In practice, people prefer to **copy and adapt** an existing workspace.
