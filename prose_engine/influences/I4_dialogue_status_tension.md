# Influence I4 — Dialogue, status and dual-track tension

**Source:** a craft guide the user supplied (sections "Dialogue, Banter & Status Dynamics", "Structure, Rhythm & Dual-Track Tension", "Anti-AI & Revision Checklist").
**Merged:** following the protocol in `INFLUENCES.md`. Every rule was checked against the measured books (330k words) before it was adopted.

Statuses:
- **ADOPTED**: the books already agree; the rule goes in as written.
- **EXTENDS**: new ground with no conflict.
- **MERGED**: the guide and the books disagree, and the rule below is the hybrid (the "love child").
- **DECLINED**: not taken, with a reason.

---

## A. Dialogue, banter and status

| # | Guide rule | Books say | Status | The rule in the blend |
|---|---|---|---|---|
| A1 | **Subtext over exposition**: test status, deflect, probe, mask vulnerability with wit | Same. It's the evasion toolkit (STYLE_BIBLE §4) | ADOPTED | Every important exchange is also a **status contest**. Before writing it, decide who is up, who is down, and what each is probing for. By the end of the exchange, status should have moved, even slightly. |
| A2 | **Earned respect through friction**: sharp, specific barbs; the reaction reveals character (humor, restraint, sudden coldness) | Same. The Gyre gate duel (B6) ends in liking | ADOPTED + EXTENDS | Barbs are built from **specifics about the other person** (their people, their trade, their body, their history), never generic insults. The *reaction* is the characterization: choose humor, restraint or sudden coldness on purpose, and make each character's default different (voice cards). An angry outburst is the weakest option. Save it for a character whose control finally breaks. |
| A3 | **Micro-beats over dialogue tags**: replace "he said angrily" with physical micro-actions | The books: *said/asked* 46% of dialogue paragraphs, untagged 29%, **action beat 19%**, other verbs 7% | **MERGED** | Replace every **adverb** tag with a beat. Yes. But **"said" stays the default**. A beat on every line is its own AI tic (the "nodded, smirked, pushed his helm back" metronome). Aim for about **1 line in 5 carrying a beat**. Each beat should reveal internal state or status, like the guard who "pushed his helm back and scraped a hand across his forehead" before baiting Solon. The audit already scores the tag mix against the books' bands. |
| A4 | **Silence as a weapon**: beats of silence and unanswered questions | Same. "Logan let the pained silence sit and grow." (B7); the books ask a question in 34% of spoken lines | ADOPTED + EXTENDS | At least one question per key exchange should **go unanswered**, met by silence, an action or a change of subject. Render the silence as **what the POV watches during it** (who looks away first, a hand that stops moving), not as "Silence hung", which is banned. |

## B. Structure, rhythm and dual-track tension

| # | Guide rule | Books say | Status | The rule in the blend |
|---|---|---|---|---|
| B1 | **Punctuation is percussion**: period, em-dash, semicolon, comma chain | Matches LINE_CRAFT §3. Semicolons are rare: 0–1.3 per 1k | **MERGED** | LINE_CRAFT's table stands. The guide adds the semicolon's **ironic** use: two tightly linked clauses whose juxtaposition is the joke or the judgment ("Hands told you what a man did for his bread; nails told you what he'd been doing when he stopped."). Stay rare: one or two per chapter, in a cold or analytical mind. |
| B2 | **Dual track of tension**: an internal problem ticking under the external interaction | Same. Solon's prophecy doubt under the gate banter (ch. 7) | ADOPTED | This is the **private clock** scene engine (CREATIVE_PARTNER §3a), and it becomes a default: **every scene longer than ~800 words runs a second track.** It surfaces three or four times, rising, and is settled by an action or a line, never by an announced decision. |
| B3 | **Paragraph framing and handoffs**: anchor the camera's scale; connect sentences by escalation, contradiction, clarification or a shift in zoom | Matches LINE_CRAFT §4 (frame → escalate or pivot → land) | ADOPTED + EXTENDS | Add the guide's four **handoff types** as the test for each sentence-to-sentence join: *escalation, contradiction, clarification, zoom shift*. If a join is none of these, the sentence is probably filler. |
| B4 | **Scansion by ear**: alternate stressed and unstressed endings; save consecutive hard stresses for finality | LINE_CRAFT measured most sentences in the books ending on a stressed word | **MERGED** | Stressed endings remain the default. **Unstressed endings are the varied note**, and that's where the guide's "alternate" applies: use them for trailing, hesitation, softness and dread, at least once a page. **Two or three hard-stressed short sentences in a row** are reserved for verdicts and impacts ("He didn't offer to help Lord Gyre stand."). |

## C. Anti-AI revision checklist

| # | Guide rule | Books say | Status | The rule in the blend, and what the audit does |
|---|---|---|---|---|
| C1 | **Participle pile-ups** ("Running down the street, shouting his name, feeling tired…") | Sentences with 2+ trailing *-ing* phrases: **0.27 per 1k** (about 1 per 3,700 words). Sentences opening on an *-ing* phrase: 0.58 per 1k (p90 1.6) | **MERGED** | One pile-up per chapter at most. Keep *-ing* openers under ~1.6 per 1,000 words. **Audit:** flags every pile-up sentence and flags *-ing* openers above that ceiling. |
| C2 | **Filtered perception**: cut "he saw", "she felt", "he noticed", "it seemed" | Filter words 1.6–5.7 per 1k; "seemed" 0.5 per 1k; "it seemed" 0.11 per 1k | **MERGED** (as LINE_CRAFT already did) | Cut perception verbs that put a pane of glass between the reader and the thing. **Keep the bare verb when perceiving is the event** ("he heard the latch"). "It seemed" is kept only for real uncertainty. **Audit:** core filter rate scored as before; every "it seemed" is flagged for review. |
| C3 | **Over-explained emotions**: never name the emotion | felt+emotion 0.04 per 1k; "was/grew/looked + emotion" **0.2 per 1k** (about 1 per 5,000 words, p90 0.62) | **MERGED** | felt+emotion stays at zero tolerance. A named emotion without "felt" ("the men looked ashamed") is allowed about **once per chapter**, when the naming does work: denial, irony, or the POV's own blunt word after the behavior has already shown it. **Audit:** flags every one with that test. |
| C4 | **Cliché AI vocabulary**: tapestry, testament, palpable, unspoken, lingered, symphony, echoed, "shiver down his spine", "a breath he didn't know he was holding" | unspoken **0**; symphony 0; "shiver down" 0; "breath… didn't know" 0; palpable 0.6 per 100k; testament 0.6 per 100k; tapestry 3.3 per 100k, echo 2.4, linger 2.1, all literal | **MERGED** | **Banned:** unspoken, symphony, "shivers down", "the breath he didn't know he was holding", palpable, "a testament to", "a tapestry of". **Rationed:** linger, echo and tapestry are fine when literal (a real tapestry, a real echo in a stairwell), once per chapter. Used figuratively, they're tics. **Audit:** banned words count against phrase cleanliness; rationed words are flagged for review. |
| C5 | **The "So What?" economy test**: cut filler; even a 60-word sentence must feel taut | Same as LINE_CRAFT Pass 1, plus the cascade rule in REGISTER_RETROSPECTIVE §2.4 | ADOPTED | During revision, ask of every word: *if I cut this, what does the sentence lose?* A long sentence earns its length by escalating at each comma (an overload chain, a cascade of renamings). If a clause could swap places with its neighbor without loss, it's padding. |

---

## What this influence changed in the engine

- **STYLE_BIBLE §4:** status contests, specific barbs and chosen reactions, the beat ratio, and unanswered questions.
- **LINE_CRAFT:** the ironic semicolon, the four handoff types, the scansion resolution, participle and AI-vocabulary rules.
- **CREATIVE_PARTNER §3a:** the private clock becomes the default second track for scenes over ~800 words.
- **Audit and baseline:** new measured bands for `participle_pileups_per_1k`, `participle_openers_per_1k`, `named_emotion_per_1k`, `it_seemed_per_1k` and `rationed_ai_words_per_1k`. New line flags for each. "unspoken" moved to the banned list. The source chapters still score 83–100 (median 95.2), so nothing the books do was banned by accident.
