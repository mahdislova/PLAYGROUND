# REGISTER: Retrospective (memory passages)

**What this is.** This is a second register for a particular kind of passage. A narrator looks back on a person or a stretch of time and compresses months into one paragraph. They work out what it meant, and they land on a reading the reader didn't see coming. The usual form is first-person past tense; close-third with past perfect also works.

**Where it came from.** A reference passage the user supplied: about 300 words, one paragraph. In it, a man hands a teenage narrator a caping knife, and the narrator decides it means she had "become a person." The full passage is **not** stored in this public repo, because we don't know who holds its rights. Short phrases are quoted below for analysis only.

**Why it needs its own rules.** On the Night Angel audit the reference passage scores **61.6 (D)**: sentences too long, no short punches, too many sentences opening on *So/But*, one block paragraph, a narrator who interprets. Every one of those "faults" is the engine of the passage. Run it through the baseline and the baseline would flatten it. So this register **overrides** parts of STYLE_BIBLE.md, and it is audited with its own checks:

```
python3 prose_engine/audit_draft.py PASSAGE.md --register retrospective
```

---

## 1. Measured shape of the reference passage

| Measure | Reference | Night Angel band (p10–p90) |
|---|---|---|
| Sentences / words | 10 / 307 | — |
| Mean sentence length | 30.7 | 8.9–12.1 |
| Shortest sentence | 16 words | ~25–38% of sentences are 1–5 words |
| Sentences of 25+ words | 40% | — (30+: 0.9–3.9%) |
| Sentences of 40+ words (cascades) | 2 (47 and 67) | rare |
| Sentences opening on a connective (*So, But, Even as, As*) | 50% | 3.3–8.1% (*And/But/So/Then*) |
| Commas per sentence | 2.5 | — |
| Paragraphs | 1 | 27–47 words each |
| Dialogue | none; speech is summarized ("the way he would talk…") | 9–53% of words |
| Named particulars (brands, places, counts) | 6 (*fifth, Swedish, Red Bulls, CVS, Zippo, Troy*) | — |
| Last word | *kill* | — |

One passage is a shape, not a statistical baseline. The audit checks for the **moves** listed below and does not try to match these numbers.

---

## 2. What makes it work: ten mechanics

### 2.1 A ring with an argument inside
The passage opens on a gesture (he presses the knife into her hands). It then leaves that moment to explain the relationship: the dares, a montage of outings, his portrait, the bond. The last two sentences come back to the gesture: "So when he pressed the caping knife into my hand…" The first time, the reader sees the gift. The second time, they understand it. **The return is where the meaning is paid out.**
> **Rule:** Open on one concrete object or gesture. Leave it. Come back to it in the last two sentences, carrying the meaning the middle built.

### 2.2 Concrete first, abstraction earned
The opening third is all hardware: caping knife, Swedish death metal, oak and steel, Red Bulls, CVS, a Zippo, a self-threading needle, a double-wide in Troy, steak, antique guns. Only after that does the vocabulary climb into *inevitability, perpetual motion, mutual understanding, conspiracy, deliberation, possibility*. Abstract nouns per 100 words double after the opening third (1.3 → 2.6). The abstractions land because the reader is already holding the objects they abstract.
> **Rule:** No conceptual noun until the reader holds something. Then let the concepts rise toward the end, one rung at a time.

### 2.3 Danger delivered flat
"So we got Red Bulls at the CVS, and he pierced my ears using a Zippo and a self-threading needle." Steak, then antique guns, joined by a plain *and*. The montage sentences are mid-length (16–23 words), joined with *and*, and have no adjectives of alarm. The menace comes from the deadpan. The narrator never says the situation was dangerous; the reader's dread does that work.
> **Rule:** Put the dangerous thing in the same grammar as the ordinary thing. No alarm words. Let *and* do the work.

### 2.4 Cumulative cascades built by renaming
The two long sentences (47 and 67 words) aren't run-ons. Each one is a base clause followed by appositives, and every appositive renames the last thing said, more precisely:
- "something automated about him"
- → "an offhanded perpetual motion"
- → "the inevitability of a weapon in his hands and the unconscious priming of the weapon to do what it was made to do"
- → an absolute phrase that drops back into the body: "his attention elsewhere as he seated rounds in the magazine and tugged the slide."

**The cascade climbs into abstraction and then lands on a physical action.**
> **Rule:** A cascade is a staircase of renamings, and each step is more exact than the last. End it on hands doing something. Ration it to one per ~120 words, with a plain sentence between cascades.

### 2.5 Connectives as engine (where the "flow" comes from)
The sentence openings are *So, Even as, As kids are, So, But, So when*. The paragraph moves like an argument: *because of this, so; despite that, but; and therefore, so when*. Each sentence answers the one before it, so the reader is pulled forward by logic rather than by events. Half the sentences open on a connective, and none of them opens the same way twice in a row.
> **Rule:** Build the paragraph as a chain of reasons and concessions. Each sentence should follow from, push against, or concede the last. Vary the connective.

### 2.6 Openers that change the camera
The ten sentences open ten different ways: a time phrase, a subordinate clause, a proverb-clause ("As kids are"), a consequence (*So*), a plain subject (*We*), an existential (*There was*), a fragment (*The way he would talk*), a concession (*But there were*), a return (*So when*), and a final subject (*He had considered me*). This variety is what lets long sentences flow instead of drone.
> **Rule:** No two neighboring sentences enter the same way. Include one fragment and one *There was* at most.

### 2.7 The double vision of the older narrator
"As kids are," "the part of me that was apparently untouched," and "my small, teenage universe" all come from an adult looking back at a child. The voice is wry about the child and never mocks her. That irony lets the passage be tender and dark at once.
> **Rule:** Give the narrator two ages. The older one names what the younger one couldn't, with dry affection and no lecture.

### 2.8 Interpretation that is owned, strange, and earned
The Night Angel rules ban a narrator who explains subtext. This register runs on interpretation, but every interpretation is:
1. **Marked as a reading**: "I took this to mean," "as if," "sometimes I felt."
2. **Strange, not obvious.** The gift doesn't mean affection; it means he saw she "might have a reason to kill."
3. **Earned** by evidence the reader has already seen.

The obvious subtext is never stated: an adult man, a teenager, "lunch dates," guns. The narrator never judges it, so the reader's unease does the judging.
> **Rule:** Interpret openly, but only to say something the reader would not have concluded. Leave the obvious danger unspoken.

### 2.9 Two vocabularies rubbing together
There are two layers of words. One is trade and street words: *caping knife, seated rounds, tugged the slide, firming up the sale rack, self-threading needle, double-wide*. The other is Latinate abstraction: *inevitability, neutralized, deliberation, conspiracy*. Then a clinical phrase drops into an emotional list: "my deliberation, my central nervous system." That category jump turns a person into an organism, which is exactly the shift in how he sees her. A quiet pun ("people of color in a town that was colorless") states a whole politics in eight words and doesn't explain it.
> **Rule:** Use the trade's real words for the hands. Use concept words for the meaning. Once per passage, drop one item from a third vocabulary (clinical, legal, liturgical) into a list.

### 2.10 Landing on the heaviest word
The sentence endings run: *steel, me, game, needle, guns, slide, audience, conspiracy, person, kill*. They are mostly concrete, stressed nouns, and the last two climb from *person* to *kill*. The final sentence is long, and its last word is a single stressed syllable that turns the whole passage.
> **Rule:** The final word is the heaviest in the passage. Build the last sentence so its rhythm drops onto it.

---

## 3. Overrides: what changes from the Night Angel baseline

| Baseline rule | In this register |
|---|---|
| Mean sentence length 9–12; 20–38% fragments | 22–35 mean; fragments rare and placed (one, or a closing pair) |
| Keep 30+ word sentences for overload chains only | Cascades are the main instrument: one per ~120 words, never three 35+ in a row |
| Paragraphs of 27–47 words; give turns their own line | One paragraph, or a few long ones; the turn happens inside the paragraph |
| Avoid *And/But/So/Then* openers | 15–60% connective openers, varied |
| No narrator explaining subtext | Interpretation allowed **if** owned, strange and earned (§2.8) |
| "not X but Y": once per 20k words | One correction-of-feeling allowed ("wasn't so much romantic as…"), at the turn |
| Dialogue 9–53% of words | Usually none; summarize speech, quote at most one short line |
| Similes: one homely comparison per beat | *as if* interpretation is fine; keep literal similes to one or two |

## 4. What does NOT change

- Specific over categorical. The abstractions are earned by the particulars (§2.2).
- No felt + emotion ("I felt afraid"). "Sometimes I felt he was trying to scare me" is fine: *felt* takes a clause, it is a reading, not a named emotion.
- No redundant modifiers, no of-chains, no AI-isms (the banned list in STYLE_BIBLE §9 still applies).
- Two or more non-visual senses. The reference has the murmur of the music, the weight of the knife, implied steak and Red Bull, and the needle.
- Stressed endings, and voice over polish.

## 5. Drafting procedure

1. **Pick the object.** It is the thing handed over, done, or found that the passage will return to. It should be strange enough to need interpreting.
2. **Pick the question.** What did that moment mean? Write the answer privately. If it's the obvious answer, it's the wrong one: find the stranger true reading.
3. **Collect 8–12 particulars**: brands, a town, a count ("fifth"), trade words, one food, one sound. Real or invented, they have to sound bought, not described.
4. **Sketch the spine.** One line per sentence, each opening with its logical move (*so, but, even as, still, which was why*). Check that the moves vary.
5. **Draft.** The montage goes in plain *and*-joined sentences. Write one or two cascades, each ending on hands. The older narrator gets one or two wry notes. The obvious danger stays unsaid.
6. **Land.** Return to the object, give the reading, and end on the heaviest word.
7. **Audit** with `--register retrospective`, then run the line-craft passes (LINE_CRAFT.md) and the creative-partner reader pass (CREATIVE_PARTNER.md §5).

### Anti-calque rule (from CREATIVE_PARTNER)
**Never copy the reference passage's sentence order.** "As kids are… / So we… / We drove to… / There was something… / The way he… / But there were… / So when…" is one particular arrangement, not the register. Reusing it fills in a template, which is the pattern problem the creative partner exists to prevent. Take the mechanics and rearrange them: put the montage in a different place, use a different connective set, a different fragment, a different landing shape.

## 6. Demonstration (original, written for this engine)

This passage uses the mechanics in a different arrangement and sets them in the gritty fantasy world. It scores **100** on `--register retrospective` and **69.4** on the baseline audit, which is expected.

> The winter I turned eleven, Hessa turned the ledger around on the table so the columns faced me. Outside, the gulls went on fighting over herring guts with a noise like a market that had lost its temper. Until then the book had been hers the way her teeth were hers. I had watched her fill it for two years across the cooperage loft, her pen scratching while she ate, once while a man bled quietly in the corner and waited for her to finish the line. Some lessons she gave on purpose. She showed me how to lift a customs seal with a warm blade and press it back, how to weigh a purse by its clink, how to smile at a tide-warden as if he were clever. The others she gave without noticing, the stillness of her face when a debtor's name came up, the patience of a woman who had already done the sum on everyone she met and was only waiting for them to agree with the total, her hands trimming a wick or re-knotting a net while her eyes stayed on the door. I was afraid of her, mostly. Still, there were nights we sat at the loft window eating fried eels out of the paper, two Ceuran girls—one of them sixty—in a city that spat the word, and the quiet between us was less like kinship than like a shared alibi. Which was why, when she turned the book toward me, I understood that I had been weighed. My quick hands. My silences. The plain arithmetic that anyone who could read that ledger could see her hanged.

**What it borrows and what it changes**

| Mechanic | How the demo uses it |
|---|---|
| Ring (§2.1) | The ledger turned → the book turned toward me |
| Montage (§2.3) | A "how to" triple instead of an *and*-chain, so the danger arrives as a lesson plan |
| Cascade (§2.4) | One portrait cascade that climbs into "the sum on everyone" and lands on hands and eyes |
| Spine (§2.5) | *Until then / Some… The others / Still / Which was why*, a different connective set from the reference |
| Older narrator (§2.7) | "mostly," and "two Ceuran girls—one of them sixty" |
| Strange reading (§2.8) | Being trusted means being able to hang her |
| Vocabularies (§2.9) | Ledger arithmetic as the third vocabulary ("weighed," "the total," "plain arithmetic") |
| Landing (§2.10) | A long-then-fragment close instead of one long last sentence; last word *hanged* |

## 7. Checklist (Pass 2 for this register)

- [ ] Opens on one object or gesture; it returns in the last two sentences, carrying a new meaning.
- [ ] The opening third has no concept nouns; the abstraction rises after it.
- [ ] The dangerous thing sits in plain grammar, with no alarm adjectives.
- [ ] There are one or two cascades, each a staircase of renamings ending on a physical action.
- [ ] Every sentence follows from, pushes against, or concedes the last, and the connectives vary.
- [ ] No two neighboring sentences open the same way.
- [ ] The older narrator appears once or twice: wry, never mocking, never lecturing.
- [ ] The interpretation is owned, strange and earned, and the obvious danger stays unsaid.
- [ ] Trade words for hands, concept words for meaning, and one item from a third vocabulary.
- [ ] The last word is the heaviest in the passage.
- [ ] The reference's sentence order is not copied.
