# Prose Replication Engine: Night Angel voice

This engine is measured from *The Way of Shadows* and *Shadow's Edge* (Brent Weeks): 140 chapters, 331,726 words. Everything runs on the Python standard library alone, with nothing to install.

| File | What it is |
|---|---|
| `analyze_metrics.py` | Phase 1. Measures any .txt, .md or .epub corpus and writes the baseline. |
| `01_stylometric_baseline.json` / `.md` | Measured fingerprint, plus chapter-level p10–p90 bands that the audit scores against. |
| `02_craft_forensics.md` | Phase 2. A 15-scene qualitative analysis covering distance, subtext, pacing, imagery and the anti-style. |
| `03_exemplar_bank.md` | Phase 3. 21 anchored passages in four modes, with key lines and annotations. |
| `extract_exemplars.py` | Resolves those anchors against your own EPUBs into `exemplars_full.local.md` (git-ignored). |
| `STYLE_BIBLE.md` | The rulebook: behavioral constraints with numeric bands, plus the three-pass verification. |
| `LINE_CRAFT.md` | Sentence-level tension: specificity, distance, earned modifiers, punctuation as meaning, stressed endings, friction inside lines, paragraph handoff, sensory friction. Each rule is reconciled against the measured books. |
| `CREATIVE_PARTNER.md` | The inner writer: voice cards, a variation ledger, a device budget and a sense check, so following the rules doesn't become a template of its own. |
| `SYSTEM_PROMPT.md` | A paste-anywhere master prompt (about 3,800 tokens) with the creative-partner protocol, original demonstration passages and a self-critique checklist. |
| `SKILL.md` | A Claude Code Skill, mirrored at `.claude/skills/my-prose-engine/SKILL.md`. |
| `audit_draft.py` | Linter. Scores a draft from 0 to 100 against the baseline, including dialogue shape (spoken-line length, clipped volleys, comeback toppers), and keeps a device ledger that flags signature moves used as a template. |
| `textio.py` | Shared loader for EPUB, TXT and MD. |

## Quick start

```bash
python3 prose_engine/audit_draft.py path/to/chapter.md
```

```bash
python3 prose_engine/audit_draft.py chapter.md --json --min-score 85
```

```bash
python3 prose_engine/extract_exemplars.py
```

```bash
python3 prose_engine/analyze_metrics.py manuscripts/
```

- The first command scores one chapter.
- The second does the same for a pipeline. It exits with status 1 below 85.
- The third builds the local full-text exemplar file from your EPUBs.
- The fourth re-measures after adding your own chapters.

## Calibration

| Text | Audit score |
|---|---|
| 136 source chapters of 800+ words (in-sample) | 83–100, median 95.3 |
| The `SYSTEM_PROMPT.md` demonstration passages | 98.9 |
| First sample chapter (robotic dialogue), before the dialogue checks existed | 98 then, 82.7 now |
| Rewritten sample chapter after the dialogue fix and the line-craft passes | 97.6 |
| A typical generic AI fantasy passage | 55 (17 banned-phrase hits) |

Because the bands come from the same chapters, the in-sample range is a sanity check, not proof that the audit generalizes. The score measures surface statistics. It can't tell whether the prose is good, so Passes 2 and 3 of the verification (the craft checklist and the creative-partner read) are not optional. The first sample chapter proved this: it scored 98 with dialogue nobody would speak.

## Copyright note

The source novels are copyrighted and this repository is public. The repo therefore holds only measurements, analysis, short quotations and location anchors. Full passages are produced only on your machine, from your own copies, into a git-ignored file.
