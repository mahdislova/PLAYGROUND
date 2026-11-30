# The New Communion — working folder

## Layout

| Path | What it is |
|---|---|
| `manuscript/` | The book. One file per chapter, one paragraph per line. **This is the source of truth.** |
| `bible.md` | Story bible: canon facts (ages, looks, money, places, timeline). Check before writing; update when canon changes. |
| `issues.md` | Editorial to-do list from the review, by priority. Tick items off as they're fixed. |
| `original/` | The untouched .docx you uploaded (October 2026 draft). Never edited. |
| `tools/build.sh` | Rebuilds the whole book: `tools/build.sh docx` (or `epub`, `md`). Output goes to `exports/`. |

## Conventions

- `*italics*` for thoughts, ship names, emphasis. `**bold**` only in front matter.
- Scene breaks: a line containing `* * *`.
- `<!-- comments -->` are notes to ourselves; they never appear in exports.
- Merged "(continued)" chapters keep their old title in a comment at the scene break.

## How we work

1. You tell me what to change: a chapter, a passage, an issue number, or a whole pass ("do I-3 everywhere").
2. I edit the chapter files with exact find-and-replace, so nothing else moves.
3. I tell you what changed. Each pass gets saved as its own snapshot (git commit), so any change can be undone.
4. If canon changes (a name, an age, a price), I update `bible.md` in the same pass.
5. When you want a readable copy, I run the build and send you the .docx.
