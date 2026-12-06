---
name: my-prose-engine
description: Use when drafting, rewriting, continuing or editing fiction in the gritty, darkly funny close-third Night Angel voice (Brent Weeks' The Way of Shadows / Shadow's Edge), or when asked to audit a chapter against that voice. Loads the measured style bible and exemplar bank, then runs a mandatory two-pass verification (stylometric audit script + craft checklist) before delivering prose.
---

# My Prose Engine (Night Angel voice)

This skill makes fiction match a voice measured from 330,000 words of *The Way of Shadows* and *Shadow's Edge*. The engine lives in `prose_engine/` at the repository root. It ships as two copies with the same content: `prose_engine/SKILL.md` and `.claude/skills/my-prose-engine/SKILL.md`.

Be honest about what it is. The engine is built from published Brent Weeks novels. It describes and imitates the craft mechanics of that voice; it doesn't copy text, and it isn't anyone's personal voice unless their own pages are added to the baseline (§5).

## 1. Load before writing (every time)

1. **Read `prose_engine/STYLE_BIBLE.md` in full.** It holds the rules and target bands.
2. **Read `prose_engine/03_exemplar_bank.md`.** It has the anchors, key lines and annotations, organized by mode:
   - A: kinetic
   - B: subtext dialogue
   - C: atmosphere and grief
   - D: interiority and wit
3. **If `prose_engine/exemplars_full.local.md` exists, read the 2–4 passages in the mode(s) the scene needs.** These are the full verbatim passages, generated locally from the user's own copies. If the file is missing and the EPUBs are present, run `python3 prose_engine/extract_exemplars.py` to make it. **Never commit or publish that file, and never quote it at length in output.**
4. **Read `prose_engine/02_craft_forensics.md`** only when you need the reasoning behind a rule, or for an EDIT that needs justification.
5. **If the task involves an existing manuscript, confirm the POV, the tense, the preceding events and canon** from the user's files first. Canon beats style.

## 2. Plan privately (WRITE mode)

Settle these before drafting. Don't show them unless asked.
- the POV and their trade or idiom
- what the POV wants in this scene, and what blocks it
- **one object or chore that carries the scene's feeling**
- **one evasion** in the key exchange (denial, counterattack, wrong-question answer, time-buying gesture, or strategic cruelty)
- the scene's mode mix (A/B/C/D)
- where the single overload chain goes, if the scene has one
- **the closing line:** 6–10 words, declarative, reframing

## 3. Draft

Follow STYLE_BIBLE §0–§9. Main targets per chapter:
- mean sentence **9–12 words**
- **21–38%** of sentences 1–5 words; **1–4%** 30+ words
- **12–31%** one-sentence paragraphs
- "said" as the default tag, with no -ly adverbs on tags
- similes **under about 2.7 per 1,000 words**, drawn from farm, household, animal, combat or body
- **zero banned phrases**

For a REWRITE, keep every plot fact and line of meaning and change only the execution. For an EDIT, return the violations by quoted line, ranked rhythm, then subtext, then imagery, then word-level, followed by the corrected passage.

## 4. Mandatory two-pass editorial verification

You may not deliver prose until both passes are done.

**Pass 1: stylometric audit (mechanical).**
1. Write the draft to a file. Use the scratchpad, or `drafts/` if the user keeps drafts in the repo.
2. Run `python3 prose_engine/audit_draft.py <draft-file>`.
3. **Target: a match score of 85 or above, and zero banned-phrase hits.** For calibration, the 136 source chapters of 800+ words score 83–100 with a median of 96. A generic AI-style passage scored 55.
4. Fix every metric marked `!` (worst first) and every line flag, then re-run. You get up to three revision rounds.
5. If the draft is under 800 words, the numbers are rough. Weight Pass 2 more heavily and say so.
6. Don't game the metrics by padding or chopping sentences at random. Every fix has to make the prose better as prose.

**Pass 2: craft read-through.** Answer each with yes, or revise. These are STYLE_BIBLE §10.
1. Are the POV's slang, trade and verdicts in the narration itself?
2. Does every emotional shift land on an object, a chore, a technique or the body?
3. Does at least one key exchange dodge, counterattack or answer the wrong question?
4. Did violence get colder and shorter, with one overload chain at most?
5. Is tenderness stung within a paragraph? Is there one line of deadpan dark wit per scene?
6. Are the similes concrete and drawn from the approved domains?
7. Does it end on a short reframing declarative, with no moral?
8. "It wasn't X. It was Y." at most once? Core filter words under 2.5 per 500?
9. Read the last five sentences aloud. Do their lengths differ noticeably?

**When you deliver,** give the prose, then a two-line verification note: the final audit score, the number of revision rounds, and anything you knowingly left outside a band and why. Don't include the full audit output unless asked.

## 5. Maintenance

- **Re-measure the baseline** after adding manuscripts (.txt, .md or .epub) to `manuscripts/`:
  `python3 prose_engine/analyze_metrics.py`
  This rewrites `01_stylometric_baseline.json` and `.md`, and the audit picks up the new bands automatically.
- **To make the engine match the user's own voice,** put their chapters in `manuscripts/` (alone, or alongside the Weeks books for a blend) and re-run. Then revise STYLE_BIBLE numbers that drift.
- **If an exemplar anchor breaks** (a different EPUB edition), `extract_exemplars.py --check` names it. Fix the anchor strings in that script.

## 6. Portable use

For Claude Projects or API pipelines with no file access, paste the block in `prose_engine/SYSTEM_PROMPT.md`. It packs the rules, original demonstration passages and the self-critique checklist into about 2,500 tokens.
