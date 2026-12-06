# Prose Replication Engine: Night Angel voice

This engine is measured from *The Way of Shadows* and *Shadow's Edge* (Brent Weeks): 140 chapters, 331,726 words. Everything runs on the Python standard library alone, with nothing to install.

| File | What it is |
|---|---|
| `analyze_metrics.py` | Phase 1. Measures any .txt, .md or .epub corpus and writes the baseline. |
| `01_stylometric_baseline.json` / `.md` | Measured fingerprint, plus chapter-level p10–p90 bands that the audit scores against. |
| `02_craft_forensics.md` | Phase 2. A 15-scene qualitative analysis covering distance, subtext, pacing, imagery and the anti-style. |
| `03_exemplar_bank.md` | Phase 3. 25 anchored passages in four modes, with key lines and annotations. |
| `04_case_study_gyre_gate.md` | Why WOS ch. 7 (Solon at the Gyre gate) is a fan favourite: ten mechanics turned into rules, the scene engines, and the set-piece rule it prompted. |
| `extract_exemplars.py` | Resolves those anchors against your own EPUBs into `exemplars_full.local.md` (git-ignored). |
| `STYLE_BIBLE.md` | The rulebook: behavioral constraints with numeric bands, plus the three-pass verification. |
| `LINE_CRAFT.md` | Sentence-level tension: specificity, distance, earned modifiers, punctuation as meaning, stressed endings, friction inside lines, paragraph handoff, sensory friction. Each rule is reconciled against the measured books. |
| `INFLUENCES.md` | The registry of everything merged into the base voice, the merge protocol (ADOPTED / EXTENDS / MERGED / REGISTER / DECLINED), precedence, dials, the drift log, and **the blend in one page**. Start here. |
| `influences/` | One file per new influence (I4 onward), plus `_TEMPLATE.md`. I4: dialogue, status and dual-track tension. |
| `REGISTER_RETROSPECTIVE.md` | A second register for memory passages, built from a reference passage the user supplied: ring structure, concrete-before-abstract, cumulative cascades, a connective spine, owned interpretation, and landing on the heaviest word. It has its own audit checks (`--register retrospective`) and an original demonstration. |
| `register_retrospective.py` | The structural checks for that register, used by `audit_draft.py`. |
| `CREATIVE_PARTNER.md` | The inner writer: voice cards, a variation ledger, a device budget and a sense check, so following the rules doesn't become a template of its own. |
| `SYSTEM_PROMPT.md` | A paste-anywhere master prompt (about 4,500 tokens) with the creative-partner protocol, original demonstration passages and a self-critique checklist. |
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
python3 prose_engine/audit_draft.py memory_passage.md --register retrospective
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
| 136 source chapters of 800+ words (in-sample) | 83–100, median 95.2 |
| The `SYSTEM_PROMPT.md` demonstration passages (all four, one file) | 95.4 |
| First sample chapter (robotic dialogue), before the dialogue checks existed | 98 then, 82.7 now |
| Rewritten sample chapter after the dialogue fix and the line-craft passes | 97.6 |
| A typical generic AI fantasy passage | 55 (17 banned-phrase hits) |
| WOS ch. 7, the fan-favourite Gyre gate chapter | 92.1; 96.3 with its banter duel declared as a set piece |

Retrospective register (`--register retrospective`):

| Text | Register score | Baseline score |
|---|---|---|
| The reference memory passage the user supplied | 100 | 61.6 |
| The original demonstration in `REGISTER_RETROSPECTIVE.md` | 100 | 69.4 |
| Opening 350 words of 8 source chapters | 32–68 | — |
| The sample chapter / generic AI sample / old demos | 57 / 39 / 54 | — |

The register checks test shape from a single ~300-word reference, not statistics. They show that a passage does the moves; they can't tell whether it sings.

Because the bands come from the same chapters, the in-sample range is a sanity check, not proof that the audit generalizes. The score measures surface statistics. It can't tell whether the prose is good, so Passes 2 and 3 of the verification (the craft checklist and the creative-partner read) are not optional. The first sample chapter proved this: it scored 98 with dialogue nobody would speak.

## Copyright note

The source novels are copyrighted and this repository is public. The repo therefore holds only measurements, analysis, short quotations and location anchors. Full passages are produced only on your machine, from your own copies, into a git-ignored file.
