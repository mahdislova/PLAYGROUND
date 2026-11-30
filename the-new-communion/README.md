# The New Communion — working folder

## Layout

| Path | What it is |
|---|---|
| `manuscript/` | The book. One file per chapter, one paragraph per line. **This is the source of truth.** |
| `bible.md` | Story bible: canon facts (ages, looks, money, places, timeline). Check before writing; update when canon changes. |
| `issues.md` | Editorial to-do list from the review, by priority. Tick items off as they're fixed. |
| `craft/characters.md` | Viewpoint profiles, character architecture, antagonist doctrines, and charged situations to return to. |
| `craft/relationship-engine.md` | How the women are won (being seen), the crew (the Open Gate), and where the reward chapters land. |
| `craft/story-plan.md` | Whole-book review: theme, the control ledger for sex scenes, revisions to Ch 1–9, the five-act shape. |
| `craft/drafting-guide.md` | How chapters get written: scene brief → draft → revision pass. |
| `original/` | The untouched .docx you uploaded (October 2026 draft). Never edited. |
| `design/` | Book design: SVG sources (cover, map, logo, fleuron), rendered images, embedded fonts (SIL OFL). |
| `tools/make_epub.py` | Builds the finished EPUB (cover, front matter, map, styled chapter openers, scene-break ornaments). Run via `tools/build.sh epub`. |
| `tools/gen_art.py`, `tools/render_art.js` | Regenerate the cover/map SVGs and render all art to PNG. |
| `tools/build.sh` | Rebuilds the whole book: `tools/build.sh docx` (or `epub`, `md`). Output goes to `exports/`. |

## Conventions

- `*italics*` for thoughts, ship names, emphasis. `**bold**` only in front matter.
- Scene breaks: a line containing `* * *`.
- `<!-- comments -->` are notes to ourselves; they never appear in exports.
- **No quotas.** No counts or targets for em dashes, sentence lengths, paragraph sizes or rhythm. Quotas are a pattern too. Punctuation and shape follow what the scene and the point-of-view character need, nothing else.

## The voice

Close third person, past tense, inside one head at a time. It reads like someone who was there telling it to you over a drink: plain words, profane when the character would be, funny because the people are funny. Each point-of-view character's mind sets the texture: Jonah thinks in iron and work and his body; Mary counts and calculates; Sable notices smells and says the rude true thing. Write the scene the way that person would live it, and let the punctuation fall where the voice puts it.

**Two registers, on purpose.** *Heat and action* run hot: dense, dash-driven, breathless, physical, sounds allowed, sentences that pile up. *Plot, talk and quiet* run plain: spoken, concrete, fewer similes, no narrator hyperbole ("the loudest thing he'd ever heard"), no stacked "Not X. Not Y. Z.", italics only for thought or real stress, characters described a detail at a time rather than head to toe. When a scene turns, from talk to sex or from planning to the fight, the register turns with it. Don't go back afterwards to tune it to a number.
- Merged "(continued)" chapters keep their old title in a comment at the scene break.

## How we work

1. You tell me what to change: a chapter, a passage, an issue number, or a whole pass ("do I-3 everywhere").
2. I edit the chapter files with exact find-and-replace, so nothing else moves.
3. I tell you what changed. Each pass gets saved as its own snapshot (git commit), so any change can be undone.
4. If canon changes (a name, an age, a price), I update `bible.md` in the same pass.
5. **Exports only on request.** All work happens in the Markdown files. I don't rebuild the EPUB or .docx after each change. When a round of changes is finished, I ask whether you want a build; nothing is exported until you say so.
