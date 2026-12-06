# 04 — Case study: the Gyre gate (WOS ch. 7)

This is the chapter where Solon arrives at the Gyre estate, trades insults with Marcus at the gate, and puts the boy lord Logan on the ground with one move. It's a fan favourite, and the user asked why. This file answers that, measures the chapter, and turns what it does into engine rules. Exemplar anchors **A6, B6, B7, C6** come from it. Quotes here are kept short; run `extract_exemplars.py` for the full passages locally.

---

## Why readers love it

1. **It introduces Logan at his worst and best within a few hundred words.** He's a showing-off boy who has been let win, and then, humiliated in front of his men, he apologizes, thanks the man who did it, and commands the room. Readers fall for a character when they watch them take a loss well. Logan becomes one of the series' most loved characters, and this is the moment the reader decides to love him.
2. **The banter is real fun, and it builds the world.** The insult duel ("you're both stupid and ugly… You can use small words" / "nursed by a troll who mistook you for one of her own") is a contest the reader can score. The jokes are made of ethnography: Ceuran raids, Sethi pirates, tattoos and face rings. You learn two cultures by watching two men insult them.
3. **"She was blind."** Three words win the duel by turning the insult on himself. Hostility becomes friendship in one laugh, and Solon "decided he liked him." It's the most quoted beat in the chapter.
4. **The competence is cut short, and that's the thrill.** There are ten minutes of setup (no armor, a real blade, hooting men, a worried Marcus, Logan's second thoughts), and then the fight is four sentences and one dirty trick: fingers through the visor. Readers love an expert who doesn't need a duel.
5. **Every first impression gets overturned.** The guard: simpleton → ass → likable. Logan: child → buffoon → leader. Solon himself: the fat foreigner → the most dangerous man there. The chapter is a string of corrected judgments, and the reader enjoys being wrong alongside Solon.
6. **A private worry ticks under all the jokes.** Was the prophecy about the duke or about his son? Should he ride for the garrison now? The comedy plays over a real decision, and the last line quietly makes it: he stays.
7. **It's warm in a grim book.** After the Warrens chapters, this is the first place where people love each other openly: the men love their boy lord, and the boy earns it. It's also the seed of the found family the series will break.

---

## Measured

| Measure | Ch. 7 | Books (chapter p10–p90) |
|---|---|---|
| Words | 2,077 | — |
| Baseline audit | **92.1** | sources 83–100, median 95.3 |
| Comeback toppers | 2 (9.6 per 10k) | 0–6.2 per 10k |
| Runs of 4+ short spoken lines | 1 (4.8 per 10k) | 0–3.2 per 10k |
| Italic thoughts | 11 (5.3 per 1k) | 0–4.3 per 1k |
| Longest spoken line | 54 words (the insult); the reply is 62 | mean 17 |

**Word budget by movement**

| Movement | Words | Share |
|---|---|---|
| Street, POV vanity, the Jadwin estate | 431 | 21% |
| Gate duel, through "She was blind" | 252 | 12% |
| Exposition-as-riddle, the estate, setup for the spar | 725 | 35% |
| **The fight** | **70** | **3%** |
| Aftermath: grace, command, invitation | 442 | 21% |

The fight is about a tenth of its setup and a sixth of its aftermath. The chapter spends its words on **before** and **after**, not **during**.

**The calibration lesson.** The fan-favourite chapter goes over three of the engine's own averages: toppers, short volleys and italics. It does so because the scene's purpose *is* a banter duel. Averages describe ordinary chapters; set pieces break them. So the engine now allows a **declared set piece** (below) instead of punishing the chapter readers love most.

---

## Ten mechanics → rules

### 1. The verdict ladder
Solon's judgment of the guard is revised in italics: *The man's a simpleton.* → *Not a simpleton, an ass.* → "he decided he liked him." The same happens to Logan, in narration this time: a child in a giant's body → "a fool boy… a buffoon" → *How does this boy command such loyalty?*
> **Rule:** When the POV meets someone who matters, give them two or three verdicts in one scene, each overturned by what the other person does. The last revision comes from an action, not a thought.

### 2. The insult duel: long, crafted, ethnographic
Banter here is **not** clipped. Solon's insult runs 54 words with a two-part history lesson. Marcus answers in the same form at 62 words, with a three-stage story of his own. Each insult is built from cultural detail (raided coasts, Sethi pirates, face rings, sea gods), so the joke and the worldbuilding are the same sentence.
> **Rule:** In a banter duel, let the insults be long and built, like little stories. Make them out of the culture, so every laugh teaches the world. The reply matches the form and climbs one step.

### 3. The self-deprecating topper wins
"She was blind." The winning line accepts the insult and pushes it further against himself. Cutting toppers make enemies; self-deprecating ones make friends. This is the one comeback the chapter spends, and it changes the relationship.
> **Rule:** Spend the chapter's one topper where it changes a relationship. If it turns hostility into liking, make it land on the speaker, not the opponent.

### 4. Exposition as a riddle someone withholds
"Is Lord Gyre gone?" / "Nawp." The guard makes Solon work out the news (the duke has left for Screaming Winds and named his son the Gyre) like a puzzle: "gone and not gone." What could have been a paragraph of briefing becomes a contest with comic friction, and Solon has to earn each fact.
> **Rule:** When information must be delivered, give it to someone who enjoys withholding it. Make the POV pry it out line by line.

### 5. A private clock under the comedy
*Dorian, my friend, I hope this was genius.* / *Not good.* / *If I go now… six, maybe seven days.* / *He said Duke Gyre, surely Dorian said Duke Gyre.* The prophecy question surfaces four times between jokes, each time sharper. It's never resolved in thought; the last line ("Yes. I think I'd like that.") quietly decides it.
> **Rule:** Run one private stake under a light scene and let it surface three or four times, rising. Resolve it by an action or a line of dialogue, never by announcing the decision.

### 6. Setup ten times longer than the fight
The reader is promised a duel by everyone in the yard: hoots, Marcus's "maybe it would be best if—", Logan "looking again at Solon's stocky build." Then four sentences: fingers, yank, twist, knife at the eye. The insult afterward is the courtesy withheld: "He didn't offer to help Lord Gyre stand."
> **Rule:** For a fight that shows mastery, spend the words on the build-up, mostly through other people's reactions, and keep the fight itself to a few verbs. Expertise reads as economy.

### 7. Humiliation answered with grace
The emotional peak isn't Solon's win. It's Logan: red-faced, "I, I deserved that," then thanks, then command. He makes the men spar until midnight, "since you seem to think sparring is entertainment," and holds a silence: "Logan let the pained silence sit and grow."
> **Rule:** Test a character by a loss in public. Their response, especially one that turns the loss into authority, is the characterization. Hold silence rather than give a speech.

### 8. Worldbuilding as opinion from an outsider
Sidlin Way is a catalog of borrowed exotic styles ("Ladeshian spires or Friaki pleasure domes…"), satirized as "money could purchase culture" and landed on a two-word verdict: "Slave money, he thought." The next line refuses to flatter the POV: "It wasn't slavery that appalled him. On his island, slavery was common." Later, an irritated aside about names maps the city's melting pot in one paragraph and ends on a sting: slave names like "Scar or Harelip."
> **Rule:** Describe a place through someone who disapproves of it. Make the catalog funny, land it on a verdict, then complicate the judge. A worldbuilding aside should end on a sting.

### 9. POV vanity tied to a problem
"Thick through the stomach and, mercifully, still thicker through the chest and shoulders." Solon's self-description is vain and funny, and his good looks are there because of the duchess problem at the Jadwin estate, not as a mirror scene.
> **Rule:** A character may describe themselves only through a vanity, a worry or a problem the description serves.

### 10. A quiet echo to close a loud scene
"He decided he liked him" (the guard) is answered at the end by "I think I'd like that" (the room, the boy, the decision to stay). After a fight and a public dressing-down, the chapter ends on its softest line.
> **Rule:** After a loud scene, close on an understated line that echoes an earlier one and quietly settles the private stake.

---

## Narration that reads the room (loosened at the user's request)

The aftermath reads the subtext twice: "They'd been letting him win because they loved him… The men weren't just pained, they were in misery." This works because the reader has already seen the reveal and the reading adds something: the men's love and their misery are the motive and cost behind the losing. The engine first set this at zero. At the user's request it now allows **0–2 per ~3,000 words**, under three conditions:
- the reader heard the subtext first
- the reading adds a motive, cost or consequence
- it is never a paraphrase of the line just spoken, and never a stock tic ("There it was.")

The audit only counts the stock tics, and it allows two. A question in the POV's head ("How does this boy command such loyalty?") is still often the stronger tool.

---

## What changed in the engine

- **Declared set pieces.** Put `<!-- set-piece: banter — reason -->` on its own line in a draft. One per ~3,000 words. It covers up to two toppers and one short-volley run in the audit, and the reason is required. With the marker, ch. 7 scores **96.3** instead of 92.1. The marker is a stated decision: the audit prints it, and a set piece with no reason gets flagged.
- **CREATIVE_PARTNER §3a: scene engines.** The verdict ladder, the withheld-riddle exposition, the private clock, the setup:payoff ratio and humiliation→grace join the variation ledger, rotated like the other tools.
- **STYLE_BIBLE §4:** a banter duel can use long crafted insult lines. The winning topper is self-deprecating when it makes a friend.
- **Narration that reads the subtext:** loosened from zero to 0–2 per ~3,000 words, under the conditions above.
- **Exemplars:** A6 (the four-sentence fight), B6 (the insult duel), B7 (humiliation and grace), C6 (Sidlin Way).
