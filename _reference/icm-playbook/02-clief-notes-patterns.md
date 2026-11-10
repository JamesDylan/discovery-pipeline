# 02 — Clief Notes (Skool) patterns

**Source:** skool.com/cliefnotes, read in Nov 2026 while logged in. Summarised, not copied. The community has 55k+ members, and the free classroom is the main teaching resource. Premium content ("The Vault") was locked, so the prepared workspace ZIPs were not reviewed.

## How the classroom is laid out
| Course | What it teaches | Useful for pipeline builders |
|---|---|---|
| **The Foundation** | Prompting → context → files → one agent → workspace → automate | Module 3 (stages, code, upkeep) is the core method |
| **AI Animations & Workflows** | A full worked video pipeline (5 stages) + browser workflows + websites | The best reference for a step-by-step learner path |
| Building Your Stack | Interfaces, remote access, infrastructure around a workflow | Read when building a harness or app |
| The Vault (Premium) | Prepared workspaces (e.g. `animation-voice-workspace` ZIP containing `START-HERE.md`, `AGENTS.md`, `anim.py`, `stages/`, `videos/`, `doctor.py`) | Shows the expected packaging shape |

## Foundation, Module 3: the method in practice
**3.1 Stages you can step into**
- **One stage, one file.** Each stage leaves exactly one file behind (audio → timed transcript → storyboard → scene → render).
- **Nothing moves until a person has looked at the last file.** That rule lives *in the map*.
- **Why this matters:** a fact error caught in the script is a 10-second text fix. The same error caught after rendering means a new voice take, new timings and new frames. *Put judgement early, where changes are cheap.*
- **Three ways to make the agent stop, weakest to strongest:**
  1. **In the map:** "Stop after each stage and wait for me." The agent nearly always follows it.
  2. **In the settings:** manual or permission mode (it asks before edits); plan mode (it only plans).
  3. **A hook:** a hard block for things that must never happen without you (sending, deleting).
- **Put your eyes where it counts.** Don't watch the deterministic steps, like transcription. Review where taste changes the result: the voice take, the storyboard, the stills.
- Stepping in is more than yes or no: add a line, stretch a beat, and most often *delete*.
- **Homework pattern:** split a job into stages, name the one file each makes, and mark the 1–2 places where your judgement matters. Those are your gates.

**3.2 Turn the steady parts into code.** Anything that runs the same way every time becomes a script. The model interprets sentences, so the same sentence can run differently each time. Keep the deterministic parts underneath, where you can open and check them.

**3.3 Keep it useful and hand it on**
- **The swamp:** AI makes drafts and versions cheap, so by week six a folder becomes a swamp and the agent picks up the old price. Fix it with an `_archive/` folder, described in the map as "retired work, never read it".
- **Three upkeep checks:**
  1. **Fresh-session test.** Open a new session and ask "what is this folder, what's in progress, what's next?" A wrong answer means the map is stale.
  2. **One home for every fact.** Prices in three files will drift apart. Keep each fact in one place and point to it. Fix the skill or contract once, and every job picks up the change.
  3. **Clear stuff out.** Archive retired work, delete generated junk, and never touch the originals or other people's files.
- **Handover test:** if the AI were turned off tomorrow, could a person still find their way around and do the work? Hand someone the folder and they read `CLAUDE.md`. Share it as a zip (a template) or a synced/Git folder (shared work).
- **Why folders:** files outlive models. Point the next model at the same folder.

## AI Animations & Workflows, Module 1: the learner path
This is the best template for teaching a non-technical user. The course structure:
1. **Welcome:** one small fictional practice project, followed end-to-end ("Sam will send the draft on Friday"). The learner writes one sentence about their *own* idea and saves it for the last lesson.
2. **Watch the whole process once** before setting anything up (a ~7-minute tour). Exercise: for one stage, write its input, its output, and the check that says it's ready.
3. **Set up the workspace.** Route A uses the prepared workspace; the AI reads `AGENTS.md` + `START-HERE.md`, explains, shows a setup plan *before installing*, runs `doctor.py`, and reports what's still missing. Route B builds your own with AI (a sample prompt asks it to propose each stage's input, output, tool and human check, show the plan first, and wait for review before building). Then it creates the project, saves the source, and writes a brief for review.
4. **Script, then voice.** Read the script aloud. Keep the original recording. Record which take was chosen.
5. **Voice → visual plan.** Transcribe, write a storyboard, match cue phrases to actual word timings, and report mismatches.
6. **Build the scene.**
7. **Fix what you see, then export.** Describe the *first moment* the viewer loses the thread ("at X, I lose it because Y; change Z"). Check a still for overlap and playback for timing. Do a small test export before the full one. Watch the real file.
8. **Next video with your own idea.** Keep the finished example intact, start a separate project, and reuse the stage instructions and saved preferences. Show the result to someone unfamiliar with it.

**Patterns to copy:**
- A fictional practice project before the real one.
- A **"Done when:"** line on every step.
- **"Show me the plan first"** before any install or build.
- A doctor/health-check script.
- A worked example kept beside new work.
- Saved preferences kept separate from per-run content.
- Credentials kept out of shared files.
- The voice, or whatever the anchor artifact is, is approved before anything downstream gets timed to it.

## Module 3 (browser workflows): repeating a checked process
- Pilot on one item. Then run a *named, bounded batch*: read → preserve → change → save → reopen → compare.
- Report one row per item, with: change, URL, checks passed, manual steps, unresolved items. **Never mark unknowns as passed.**
- A scheduled job or saved shortcut is not proof that it ran successfully.
- Separate the mechanical edit from the work around it (research, writing, verification). Plan your time for the work around it.

## Community lessons (real-world)
- **Automation that "worked" never ran unattended** (an Instagram scheduler post). It worked whenever tested by hand, but crashed every time it ran unattended, from day one. Lessons:
  - Test the *unattended* path.
  - Laptop schedulers stop when the laptop sleeps.
  - Don't switch off the old system until the new one has fired on its own.
- **Real-footage video pipelines** (a "camera to YouTube/Instagram" thread):
  - Skip CapCut. It has no official API, and community MCPs break.
  - The suggested ICM staging:
    1. Whisper word timestamps.
    2. AI picks the cuts and writes them to a file. (`auto-editor` is optional, for removing silences.)
    3. ffmpeg cuts; Remotion adds captions and graphics.
    4. **A person watches. Don't skip it.**
    5. Upload via the YouTube Data API or Instagram Graph API.
- Practitioners say a pipeline needs **weeks of refining instructions** before output is consistent. *"Once the style is down, Claude does the rest."* Budget for that iteration, rather than expecting it to work on day one.
- Most members build for content production. Generative-video pipelines are common; pipelines that edit real footage are rarer, so there's less prior art to copy.
