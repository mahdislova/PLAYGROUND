---
name: my-prose-engine
description: Use when drafting, rewriting, continuing or editing fiction in the gritty, darkly funny close-third Night Angel voice (Brent Weeks' The Way of Shadows / Shadow's Edge), or when asked to audit a chapter against that voice. Also covers retrospective memory passages (a narrator compressing time into one long, flowing paragraph that lands on a strange reading) via its second register. Loads the measured style bible, exemplar bank, creative-partner protocol and line-craft guide, drafts from the characters, then runs a mandatory three-pass verification (stylometric audit, craft checklist, creative-partner read) before delivering prose.
---

# My Prose Engine (Night Angel voice)

This skill makes fiction match a voice measured from 330,000 words of *The Way of Shadows* and *Shadow's Edge*. The engine lives in `prose_engine/` at the repository root. It ships as two copies with the same content: `prose_engine/SKILL.md` and `.claude/skills/my-prose-engine/SKILL.md`.

Be honest about what it is. The engine is built from published Brent Weeks novels. It describes and imitates the craft mechanics of that voice; it doesn't copy text, and it isn't anyone's personal voice unless their own pages are added to the baseline (§5).

## 1. Load before writing (every time)

1. **Read `prose_engine/STYLE_BIBLE.md` in full.** It holds the rules and target bands.
0. **Read `prose_engine/INFLUENCES.md` §4 (the blend in one page) and §2's precedence list.** The base is the measured Night Angel voice. Influences the user has merged in (I1 line craft, I2 the retrospective register, I3 the Gyre gate scene engines, I4 dialogue/status/dual-track tension, and later ones in `prose_engine/influences/`) shape it into the user's own blend. If the user sets a dial ("more banter", "pure Weeks", "go full retrospective"), apply it and name it in the delivery note.
1a. **Read `prose_engine/CREATIVE_PARTNER.md` in full.** The partner is the inner writer that keeps the prose human and varied. Rules followed to the letter become a template, and the partner decides where to bend them. It outranks the bible and the audit whenever it can name a reason (never on banned phrases or canon).
1b. **Read `prose_engine/LINE_CRAFT.md` in full.** It sets each sentence's intention: specific nouns and verbs, no distancing frames, earned modifiers, punctuation that means something, stressed endings, friction inside lines, two non-visual senses per scene, and paragraphs that frame, escalate and land.
1c. **Read `prose_engine/influences/I4_dialogue_status_tension.md`** for any scene with a key exchange, since its merged rules (status contests, the beat ratio, silence, the anti-AI pass) apply everywhere.
1d. **If any passage is retrospective** (a narrator looking back, compressing weeks or years into a paragraph, working out what a person or a moment meant), **read `prose_engine/REGISTER_RETROSPECTIVE.md` in full.** That passage runs on its own register: long cumulative sentences, a connective spine, owned interpretation, a ring back to the opening object, and a landing on the heaviest word. It overrides the bible's rhythm rules for that passage only. Never copy the reference passage's sentence order.
2. **Read `prose_engine/03_exemplar_bank.md`.** It has the anchors, key lines and annotations, organized by mode:
   - A: kinetic
   - B: subtext dialogue
   - C: atmosphere and grief
   - D: interiority and wit
   (A6, B6, B7 and C6 come from the Gyre gate chapter: the four-sentence fight, the insult duel, humiliation answered with grace, and architecture as opinion.)
3. **If `prose_engine/exemplars_full.local.md` exists, read the 2–4 passages in the mode(s) the scene needs.** These are the full verbatim passages, generated locally from the user's own copies. If the file is missing and the EPUBs are present, run `python3 prose_engine/extract_exemplars.py` to make it. **Never commit or publish that file, and never quote it at length in output.**
3a. **Read `prose_engine/04_case_study_gyre_gate.md`** when a scene involves a banter duel, a first meeting, a demonstration of mastery or a character taking a public loss. It holds the scene engines (verdict ladder, withheld riddle, private clock, setup ≫ fight, humiliation → grace) and the set-piece rule.
4. **Read `prose_engine/02_craft_forensics.md`** only when you need the reasoning behind a rule, or for an EDIT that needs justification.
5. **If the task involves an existing manuscript, confirm the POV, the tense, the preceding events and canon** from the user's files first. Canon beats style.

## 2. Plan privately (WRITE mode)

Settle these before drafting. Don't show them unless asked.
- the POV and their trade or idiom
- what the POV wants in this scene, and what blocks it
- **a voice card for every speaking character** (CREATIVE_PARTNER §2): talk volume (make them differ), habit when cornered, verbal fingerprint, what they'd never say
- **the ledger choices for each scene** (CREATIVE_PARTNER §3): opening type, what carries the feeling, subtext tool, ending type and kind of wit. Each must differ from the scene before.
- **the one rule this scene breaks on purpose, and why**
- **the scene engine, if any** (CREATIVE_PARTNER §3a), different from the last chapter's, and whether the scene is a declared set piece (`<!-- set-piece: kind — reason -->`)
- **for a retrospective passage** (REGISTER_RETROSPECTIVE §5): the object it rings back to, the strange true reading it lands on, 8–12 named particulars, and a one-line connective spine

## 3. Draft from the people, then edit toward the rules

- **Write the conversation the way these people would actually have it.** Overhear it, mess included, then cut.
- **Then revise toward STYLE_BIBLE §0–§9.** Main targets per chapter:
  - mean sentence **9–12 words**
  - spoken lines averaging **10–27 words**, with about a third running 15+
  - **12–31%** one-sentence paragraphs
  - "said" as the default tag, or no tag; no -ly adverbs on tags
  - similes **under about 2.7 per 1,000 words**
  - the device budget respected
  - **zero banned phrases**
- **Line-craft revision (LINE_CRAFT §5), before the audit:** (1) specificity and cut, (2) cadence and friction, (3) voice preservation.
- **REWRITE:** keep every plot fact and line of meaning; change only the execution.
- **EDIT:** return the violations by quoted line, ranked rhythm, then dialogue humanity, then subtext, then imagery, then word-level. Follow with the corrected passage.

## 4. Mandatory three-pass verification

You may not deliver prose until all three passes are done.

**Pass 1: stylometric audit (mechanical).**
1. Write the draft to a file. Use the scratchpad, or `drafts/` if the user keeps drafts in the repo.
2. Run `python3 prose_engine/audit_draft.py <draft-file>`. **For a retrospective passage, put it in its own file and run it with `--register retrospective`.** The baseline audit is expected to fail that register (the reference passage scores 61.6 there), so don't "fix" it toward the baseline. When a chapter mixes registers, audit the chapter without the passage and the passage on its own.
3. **Target: 85 or above, zero banned-phrase hits and no device overruns.** For calibration, the 136 source chapters of 800+ words score 83–100 with a median of 95.3. A generic AI-style passage scores about 55.
4. Fix every `!` metric and line flag **by rewriting**, then re-run. You get up to three revision rounds.
5. **Never raise a number by damaging prose.** No bolted-on tags, no randomly chopped sentences. The first sample chapter scored 98 while its dialogue was robotic. The score can't hear people.
6. If the draft is under 800 words, the numbers are rough. Weight Passes 2 and 3 more heavily, and say so.

**Pass 2: craft checklist.** Answer every question in STYLE_BIBLE §10 Pass 2 with yes, or revise. The checklist covers distinct voices, whether a real person would say each line, evasion variety, ending variety and the device budget.

**Pass 3: creative partner read** (CREATIVE_PARTNER §5). Read once as a reader. Mark where the rules show, where it's predictable, and where it doesn't make sense, then revise those places. Re-run the audit afterward. If the partner judges a revision better even though it pushes a metric out of band, keep it and note it.

**When you deliver,** give the prose, then a delivery note of two or three lines:
- the final audit score and number of revision rounds
- the rules deliberately broken, and why
- anything the partner overruled the audit on

## 5. Maintenance

- **Re-measure the baseline** after adding manuscripts (.txt, .md or .epub) to `manuscripts/`:
  `python3 prose_engine/analyze_metrics.py`
  This rewrites `01_stylometric_baseline.json` and `.md`, and the audit picks up the new bands automatically.
- **To make the engine match the user's own voice,** put their chapters in `manuscripts/` (alone, or alongside the Weeks books for a blend) and re-run. Then revise STYLE_BIBLE numbers that drift.
- **If an exemplar anchor breaks** (a different EPUB edition), `extract_exemplars.py --check` names it. Fix the anchor strings in that script.

- **Adding an influence.** When the user pastes a guide, passage or chapter and asks to add or incorporate it, follow `prose_engine/INFLUENCES.md` §2:
  1. Store it in `prose_engine/influences/` using `_TEMPLATE.md`. A copyrighted passage gets anchors and short quotes only.
  2. Analyse what makes it work, starting with whatever the user asked first.
  3. Measure each rule against the books and mark it ADOPTED, EXTENDS, MERGED, REGISTER or DECLINED. MERGED rules are hybrids, not wins for either side.
  4. Add audit checks for what can be measured, and re-run the source chapters. They should stay at roughly 83–100 with a median around 95 unless a drift is deliberate.
  5. Wire it into the owning layer, SYSTEM_PROMPT.md and this skill, and update INFLUENCES.md §1, §3 and §4.
- **Loosening or tightening a rule** at the user's request: change it everywhere it's stated (the bible, partner, system prompt, audit), and log it in the INFLUENCES.md §3 drift table.

## 6. Portable use

For Claude Projects or API pipelines with no file access, paste the block in `prose_engine/SYSTEM_PROMPT.md`. It packs the rules, the creative-partner protocol, original demonstration passages and the self-critique checklist into about 4,500 tokens.
