# 06 — Case study: a short-form video pipeline (Nov 2026)

**Brief:** short-form vertical video (Instagram Reels) for a solo creator, a musician-educator. The goal was to promote a newsletter and a web app. The operator is learning AI tools.
**Delivered:** a zipped ICM workspace (v0.1) plus publishing commands for a public GitHub repo. Repo: `JamesDylan/n1ghtmar3cat-shorts` (check it's live).

## Decisions from the question round
| Question | Choice | Effect on the design |
|---|---|---|
| Source of visuals | Real footage + motion graphics | Guardrail: no AI faces, voices or music. Overlays are text cards and screenshots |
| Who edits | Script auto-edits (ffmpeg) | Whisper → AI cut list → ffmpeg render. The person reviews the MP4 |
| Runtime and skill | Unknown, so support both | `CLAUDE.md` + `AGENTS.md`; Stage 00 explains before installing; learning levels |

## Stage map
| # | Stage | Output | Who | Gate |
|---|---|---|---|---|
| 00 | Setup | filled `_config/`, test Reel | AI + person | ⛔ each part |
| 01 | Ideas | 5 ideas → `ideas/backlog.md` | AI | ⛔ pick |
| 02 | Brief | `brief.md` (one point, viewer, hook, ask, proof, footage plan) | AI | ⛔ |
| 03 | Script + shot list | `script.md`, `prompter.txt` (3 hooks, beat table, shots grouped by setup) | AI | ⛔ read aloud |
| 04 | Capture | `clips/`, `footage.md` | **Person films**; script checks in | only if footage is missing |
| 05 | Transcribe | `words.json`, `transcript.md` | script (faster-whisper, local) | — |
| 06 | Cut list | `cut.json` (schema in references) + `cut-notes.md` | AI | ⛔ |
| 07 | Render | `reel_vN.mp4`, `cover.jpg`, `render-report.md` | script (ffmpeg) | — |
| 08 | Review | `review-notes.md`, loops back to 07 | **Person** (phone, with and without sound) | ⛔ only the person approves |
| 09 | Publish pack | `publish.md` (caption, tags, cover, alt text, pinned comment, checklist) | AI; **the person posts** | ⛔ |
| 10 | Learn | weekly review → `shared/learnings.md` | AI proposes, person approves | ⛔ |

## Patterns worth reusing in any content pipeline
- **The ideas stage fans out into a backlog.** `new_video.py --idea N` starts a run from a backlog row.
- **The brief template forces one point.** "If you need 'and', it's two videos."
- **Write 3 hook options, and film all 3.** Filming is cheap, and the cut stage picks the best.
- **The shot list is grouped by setup**, so the person films each setup once. A prompter version of the script is included.
- **Sound-off test:** read only the on-screen text column. Does it still make the point?
- **The cut list is JSON with a schema.** Times are in source-clip seconds for segments and output-timeline seconds for overlays. The person can nudge the numbers by hand.
- **Review notes use the form** "at 0:07 X is wrong, I want Y". Each note becomes an exact cut.json change. General notes are routed back to the factory.
- **The format library** holds reusable beat shapes (One Fix, Before/After, Myth, Story, Product-in-20, Post Teaser…), with a default mix: 2 teach, 1 story, 1 product per 4.
- **The CTA library points to the offers file**, never copying its values.
- **The learn stage measures business signals** (saves, link taps, signups) plus edit rates.

## Tools built (Python + ffmpeg, about 450 lines)
- `doctor.py`: python, ffmpeg/ffprobe, libass, loudnorm, faster-whisper, fonts, optional node.
- `new_video.py`: dated run folder, stage subfolders, STATUS checklist, edits log, backlog seeding.
- `ingest.py`: inbox → `clips/` renamed A, B, C…; ffprobe report (duration, resolution, fps, orientation, rotation, audio); warnings.
- `transcribe.py`: faster-whisper with word timestamps, VAD, and a custom vocabulary as `initial_prompt`.
- `render.py`, in order:
  1. Cuts each segment, with a 10 ms fade at each edge.
  2. Scales and crops to 1080×1920 with a `crop_x` focus.
  3. Generates silent audio for clips without sound; supports audio replacement.
  4. Builds the end card and joins everything with concat.
  5. Writes an ASS subtitle file: word-pop captions with the active word highlighted, plus text cards.
  6. Overlays images inside the safe zone, with warnings.
  7. Adds the music bed, sidechain-ducked under the voice.
  8. Normalises loudness in two passes (−14 LUFS / −1 dBTP), adds a cover still, and writes a report.
  9. Versions the output.
  Runs ffmpeg from a temp dir so the ASS path is Windows-safe.

## Testing done
- **Run end-to-end on synthetic clips:** a horizontal testsrc and a vertical clip, a sine bed, PNG logo and screenshot, a hand-made `words.json` and `cut.json`. The draft render took ~9 s.
- **Visually checked a 4-frame tile:** the hook card, highlighted pop captions, the image overlay, the end card with logo.
- **Second path:** seeding from the backlog, versioning v1 → v2, the no-transcript warning.
- **Not tested:** `transcribe.py`, because faster-whisper wouldn't install in the sandbox. This was flagged in the README and the hand-off. First real test: the operator's Stage 00 test drive.

## Known gaps and next steps
- Captions of 3 words at 92 pt can wrap on long words. Tune the size or `maxw` after the first real run.
- B-roll over continuing voice isn't supported in v1 (use image overlays instead).
- Platform figures (safe zones, hashtag cap) are community guidance. Re-check them every quarter.
- The app/harness is deferred until 3 real Reels are done (see `04-design-decisions.md`).

## Time and effort (for planning)
| Part | Effort |
|---|---|
| Research (paper via subagent, ~10 Skool lessons and threads, operator research via subagent, specs search) | ~40% |
| Writing (factory + contracts + START-HERE) | ~35% |
| Tools + test | ~25% |
