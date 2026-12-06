# INFLUENCES — the base, what's been merged into it, and the voice it's becoming

The engine began as one measured voice: *The Way of Shadows* and *Shadow's Edge*. That remains **the base**, the DNA. Each time the user brings in something they love (a craft guide, a passage, a chapter), it's merged in as an **influence**. The goal is not a pure Weeks imitation, and not a pile of rulebooks. It is a **blend**: a voice that is recognisably descended from the base but is the user's own mixture.

This file is the registry and the merge protocol. Read §4 (the blend in one page) before every drafting session.

---

## 1. The layers

| ID | Layer | File | Scope | Weight | What it brought |
|---|---|---|---|---|---|
| **B** | **Base: Night Angel, measured** | `STYLE_BIBLE.md`, `01_stylometric_baseline.*`, `02_craft_forensics.md`, `03_exemplar_bank.md` | global | — | Rhythm bands, dialogue shape, imagery, the cynical close-third voice, the device ledger |
| P | Creative partner (the inner writer) | `CREATIVE_PARTNER.md` | global | arbiter | Voice cards, the variation ledger, rule-breaking with reasons, the reader's pass. It decides how the other layers are applied in each scene |
| I1 | Line-craft guide (writer friend) | `LINE_CRAFT.md` | global | normal | Sentence intention, specificity, no distancing frames, punctuation as meaning, stressed endings, paragraph handoff, 2+ senses |
| I2 | Retrospective register (user-supplied passage) | `REGISTER_RETROSPECTIVE.md` | register: memory passages | strong within scope | Ring structure, concrete-before-abstract, cumulative cascades, a connective spine, owned interpretation |
| I3 | Gyre gate case study (WOS ch. 7) | `04_case_study_gyre_gate.md` | scene engines | normal | The verdict ladder, the withheld riddle, the private clock, setup ≫ fight, humiliation → grace, declared set pieces |
| I4 | Dialogue, status and dual-track tension | `influences/I4_dialogue_status_tension.md` | global | normal | Status contests, specific barbs, the beat ratio, silence as a weapon, a second track in every long scene, the anti-AI checklist |

New influences go in `influences/` as `I5_…`, `I6_…`, using `influences/_TEMPLATE.md`. (I1–I3 predate the folder and stay where they are.)

---

## 2. How an influence is merged (the protocol)

1. **Store it.** Put it in `influences/` using the template, with its source and scope. A copyrighted passage gets anchors and short quotes only.
2. **Reconcile every rule against the measured base.** Measure what the books actually do (`analyze_metrics.py` has the machinery) and give each rule a status:
   - **ADOPTED**: the base already agrees.
   - **EXTENDS**: new ground; no conflict.
   - **MERGED**: they disagree, and a hybrid rule is written. **This is where the love child is made.** Neither side simply wins; the new rule keeps what each was right about. (Example: "micro-beats over tags" + the books' 46% *said* → *replace adverb tags with beats, keep "said" as the default, about 1 line in 5 carries a beat.*)
   - **REGISTER**: the rule is true only in a scope (memory passages, set pieces), so it gets a switch instead of a global change.
   - **DECLINED**: not taken, with a reason written down.
3. **Make the measurable parts auditable.** Add metrics or flags, then re-run the source chapters. If the books start failing a check, the check is wrong for the base. Either loosen it, or record it as a deliberate **drift** (§3).
4. **Wire it in.** Add it to the layer that owns it (dialogue → STYLE_BIBLE §4, sentence → LINE_CRAFT, scene → CREATIVE_PARTNER §3a, a register → its own file), and update SKILL.md and SYSTEM_PROMPT.md.
5. **Update §4 below** so the one-page blend stays true.

### Precedence when layers conflict
1. **Canon** (the user's manuscript facts) beats everything.
2. **The user's explicit instruction** for this piece ("make it less strict on that").
3. **A REGISTER rule inside its scope** (memory passages, a declared set piece).
4. **MERGED rules**: the hybrid already settled the conflict.
5. **The base measurements** (bands) for rhythm and shape.
6. **Unmerged influence defaults.**

The **creative partner** applies all of this scene by scene, and may break any rule except canon and the banned list, if it can say why in one sentence.

### Weights and dials
Each influence has a default weight. The user can turn one up or down for a piece in plain words:
- "lean harder on the line-craft guide" → apply I1's three passes twice
- "more Gyre-style banter" → plan a declared set piece and a verdict ladder
- "keep it pure Weeks this time" → base and partner only
- "go full retrospective" → I2 governs the whole piece, audited with `--register retrospective`

State the dial setting in the delivery note.

---

## 3. Drift log: where the blend deliberately differs from pure Weeks

The match score measures distance from the base. These are the places where the blend chose to differ, so a lower number there isn't a failure.

| Drift | From | Pure Weeks | The blend |
|---|---|---|---|
| Memory passages run on their own rhythm | I2 | rare; summary is brisk | long cascades, a connective spine, owned interpretation (audited with `--register retrospective`) |
| Felt+emotion | I1 | 0.04 per 1k | zero tolerance |
| Named emotions | I4 | 0.2 per 1k | about once per chapter, and only when it does work |
| AI-flavored vocabulary | I4 | uses linger/echo/tapestry literally, ~2 per 100k each | literal once per chapter; figurative never; "unspoken" banned |
| Participle pile-ups | I4 | ~1 per 3,700 words | at most one per chapter |
| Second track of tension | I3/I4 | common, not universal | every scene over ~800 words |
| Narration reading the subtext | user | does it after reveals | 0–2 per ~3,000 words, only after the reader heard it, only if it adds something |
| Banter set pieces | I3 | the fan-favourite chapter exceeds the topper and volley averages | one declared set piece per ~3,000 words may do the same |

---

## 4. The blend in one page (read before drafting)

- **Who's talking.** Close third (or first person in memory passages), cynical, funny, trade-minded. The world is seen through what the POV does for a living and what they disapprove of.
- **Sentences.** Mostly short and plain, mean 9–12 words, with real variety: fragments that land and 20–30 word lines that gather. Stressed endings by default; unstressed endings for hesitation and dread; runs of hard stops for verdicts. No participle pile-ups. Every sentence-to-sentence join is an escalation, a contradiction, a clarification or a zoom shift.
- **Words.** Specific nouns and trade verbs. Plain verbs for getting from place to place. No distancing frames, no felt+emotion, no AI vocabulary. Modifiers have to earn their place.
- **Dialogue.** People talk like people: lines average in the teens, a third run long, and voices differ. Every key exchange is a status contest. Barbs are specific to the person; reactions are chosen (humor, restraint, sudden coldness); outbursts are rare. "Said," or nothing, by default; about one line in five carries a beat that reveals state. Questions go unanswered, and silence is shown by what the POV watches during it.
- **Scenes.** Every long scene runs two tracks: the interaction, and a private clock underneath. Each scene has one engine at most (verdict ladder, withheld riddle, setup ≫ fight, humiliation → grace, outsider's verdict), rotated. One set piece may break a budget, with a reason. Violence is short, and its setup is long.
- **Memory.** When the narrator looks back: open on an object, ring back to it, concrete before abstract, one or two cascades that end on hands, a connective spine, a strange owned reading, and land on the heaviest word.
- **The partner.** Draft from the people, then edit toward the rules, and break one on purpose. Read it as a reader at the end.

---

## 5. How to use it

**Writing with the blend:**
- Ask for a chapter or scene, or type `/my-prose-engine` with your brief. The skill loads the base, this file, and the layers the scene needs.
- Add a dial in plain words if you want ("more banter", "pure Weeks", "go full retrospective").
- You'll get the prose plus a short delivery note: the audit score, the rules broken on purpose, the dial setting, and anything the partner overruled.

**Adding a new influence:**
- Paste it (a guide, a passage you love, a chapter) and say **"add this as an influence"**, plus anything you want emphasized.
- I run the protocol in §2. You get back:
  - what you love about it, analysed
  - which rules agree with the base, which conflict, and how each conflict was merged
  - what became auditable
  - the new line in §1 and any drift in §3

**Changing your mind:** say "make X less strict" or "drop I3's set-piece rule". The change is recorded in the influence file and in §3, so the blend's history stays readable.
