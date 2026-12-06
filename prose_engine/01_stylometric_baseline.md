# 01 — Stylometric Baseline

Generated 2026-12-06T14:16:56 by `analyze_metrics.py`. Sources: *Shadow's Edge* (73 chapters, 163,669 words), *The Way of Shadows* (67 chapters, 168,057 words).

All counts are measured, not estimated. Method notes are at the end. The `chapter_bands` block in the JSON (p10–p90 across chapters) is what `audit_draft.py` scores against.

## 1. Sentence & paragraph architecture

| Metric | Combined | Shadow's Edge | The Way of Shadows |
|---|---|---|---|
| Words | 331,726 | 163,669 | 168,057 |
| Sentences | 32,448 | 15,900 | 16,548 |
| Mean sentence length (words) | 10.22 | 10.29 | 10.16 |
| Median sentence length | 8.0 | 8.0 | 8.0 |
| Std. dev. (burstiness) | 7.47 | 7.47 | 7.46 |
| Coefficient of variation | 0.73 | 0.726 | 0.735 |
| Mean jump between adjacent sentences | 6.9 | 6.95 | 6.85 |
| % fragments (1–5 words) | 30.71 | 30.03 | 31.36 |
| % long (30+ words) | 2.32 | 2.28 | 2.36 |
| Narration-only mean sentence length | 11.0 | 11.1 | 10.91 |
| Mean paragraph length (words) | 34.3 | 34.54 | 34.08 |
| Median paragraph length | 26.0 | 25 | 26 |
| % one-sentence paragraphs | 22.09 | 21.88 | 22.29 |

**Sentence length distribution (% of sentences):** 1-5: 30.71%, 6-10: 30.9%, 11-15: 18.74%, 16-20: 10.19%, 21-29: 7.14%, 30-39: 1.81%, 40+: 0.51%

**Paragraph size distribution (% of paragraphs):** 1 sentence: 22.09%, 2-3 sentences: 41.75%, 4-6 sentences: 26.26%, 7+ sentences: 9.91%

Sentence-length p10/p25/p75/p90: 3 / 5 / 14 / 20; longest: 78.

## 2. Syntactic habits (per 1,000 words unless marked)

| Habit | Combined | Shadow's Edge | The Way of Shadows |
|---|---|---|---|
| Em-dashes | 3.94 | 4.33 | 3.55 |
| Semicolons | 0.52 | 0.49 | 0.55 |
| Colons | 0.64 | 0.69 | 0.58 |
| Parentheticals | 0.03 | 0.02 | 0.03 |
| Italic spans | 2.21 | 1.63 | 2.77 |
| % paragraphs that are italic thought | 1.79 | 1.75 | 1.83 |
| Ellipses | 0.92 | 1.04 | 0.8 |
| Exclamation marks | 2.02 | 1.7 | 2.33 |
| Similes (like a / as if / as though) | 1.59 | 1.49 | 1.7 |
| Questions in narration | 1.68 | 1.93 | 1.43 |
| % sentences opening with And/But/So/Or/Yet/Then | 5.67 | 5.25 | 6.07 |
| % sentences opening with a pronoun | 21.91 | 22.4 | 21.44 |

Conjunction openers (% of all sentences): And 1.24%, But 2.27%, So 0.89%, Or 0.24%, Yet 0.02%, Then 1.01%

Top sentence openers: He (2823), The (2505), I (1410), It (1390), Kylar (1111), She (1028), You (750), But (736), If (535), They (458), What (442), And (401), Logan (381), I'm (363), He'd (362), A (361), His (354), There (342), Then (328), No (291), So (290), That (283), In (276), Durzo (234), It's (224)

## 3. Lexical profile

- Type-token ratio (raw, whole corpus): **0.0424** (falls with length; not comparable to a chapter).
- Standardised TTR (mean over 1,000-word windows): **0.4316** — use this one for drafts.
- `-ly` adverbs: **10.01 per 1,000 words**.
- Filter words (full list): **11.43 per 1,000**; core seven (felt/saw/heard/noticed/wondered/seemed/realized): **3.62 per 1,000** = **1.81 per 500**.

Filter-word breakdown (per 1,000 words): felt 0.97, feel 0.48, feels 0.02, feeling 0.19, saw 1.12, see 1.45, sees 0.02, heard 0.54, hear 0.26, noticed 0.13, notice 0.11, wondered 0.14, wonder 0.08, seemed 0.52, seem 0.1, seems 0.05, realized 0.2, realize 0.04, watched 0.2, knew 1.29, thought 1.28, decided 0.13, smelled 0.05, looked 2.03

**Top 50 narration verbs (past-tense forms):** said (2185), looked (665), asked (577), knew (360), made (328), saw (324), thought (317), felt (306), turned (275), came (207), left (204), stood (202), pulled (198), took (192), tried (179), wanted (178), let (169), seemed (169), went (167), held (161), put (150), told (146), grabbed (145), stopped (143), smiled (142), cut (137), killed (134), got (133), heard (131), walked (129), found (124), started (122), stepped (118), opened (111), shook (108), dropped (107), ground (106), moved (105), fell (103), sat (99), lost (98), caught (97), laughed (97), set (95), hit (94), meant (92), drew (92), kept (90), passed (89), stared (87)

**Top 50 sensory adjectives:** black (223), dead (175), red (108), white (93), dark (82), blue (73), cold (70), thick (64), hot (59), low (52), thin (49), invisible (49), gray (46), broken (43), dying (42), green (41), heavy (38), warm (34), sick (34), burning (33), bloody (30), brown (29), silver (29), silent (28), tired (27), sharp (25), pale (24), glowing (24), golden (24), bright (20), dirty (20), visible (20), cool (19), wet (19), frozen (19), quiet (18), torn (17), soft (16), bitter (15), blind (14), blond (14), exhausted (14), yellow (13), foul (13), raw (12), ringing (11), ragged (10), sweet (10), metallic (10), rank (10)

**Sensory domain share (of sensory-adjective hits):** sight 45.28%, touch 24.33%, body_pain 20.14%, sound 6.23%, smell_taste 4.02%

**Top 30 `-ly` adverbs:** really (185), barely (133), probably (128), suddenly (109), slowly (101), finally (95), quickly (82), exactly (70), actually (59), immediately (52), nearly (50), obviously (50), quietly (49), surely (48), usually (47), instantly (43), simply (42), totally (38), directly (38), easily (36), abruptly (36), merely (30), apparently (29), gently (28), completely (27), especially (27), perfectly (24), silently (23), certainly (23), absolutely (22)

**Top content words (narration):** kylar (2325), said (2185), logan (806), looked (665), man (642), eyes (634), durzo (578), asked (577), face (499), time (439), azoth (432), blint (428), vi (402), men (396), hand (393), elene (371), knew (360), jarl (350), away (340), made (328), saw (324), thought (317), something (312), never (311), felt (306), sword (304), solon (294), momma (293), see (290), door (277), head (276), turned (275), way (272), first (260), every (259), hands (255), around (255), master (254), k (253), long (252)

## 4. Dialogue mechanics

- Dialogue share of all words: **28.67%** (narration 71.33%).
- Paragraphs containing dialogue: **57.16%**.
- Dialogue paragraph attribution: said/asked **45.68%**, other speech verb **6.71%**, action beat only **18.74%**, untagged **28.86%**.
- Contractions: **60.38 per 1,000 dialogue words**, **26.64 per 1,000 narration words** (narration contracts too — close third).
- **Spoken line length** (words of speech per dialogue paragraph): mean **17.21**, median **9.0**, p25 4, p75 19, p90 43.
- Spoken lines of 5 words or fewer: **34.22%**; 15+ words: **32.5%**; lines containing a question: **34.42%**.
- Short-volley runs (4+ consecutive dialogue paragraphs of ≤5 spoken words): **0.63 per 10k words**.
- Comeback toppers (two consecutive ≤6-word lines sharing a content word, e.g. "They do that." / "I know they do that."): **1.9 per 10k words**.
- Speech verbs actually used: said (2185), asked (577), told (146), say (101), laughed (97), began (74), called (66), shouted (54), screamed (40), ask (37), finished (33), whispered (33), cried (32), breathed (32), continued (31), roared (27), snapped (26), demanded (26), sighed (23), answered (21)

## 5. Chapter-level tolerance bands (used by the audit)

| Metric | p10 | median | p90 |
|---|---|---|---|
| sentence_length.mean | 8.91 | 10.28 | 12.08 |
| sentence_length.stdev | 6.39 | 7.33 | 8.3 |
| burstiness_cv | 0.633 | 0.71 | 0.795 |
| pct_fragments_1_5 | 20.62 | 30.31 | 38.38 |
| pct_long_30_plus | 0.88 | 2.22 | 3.88 |
| adverb_ly_per_1k_words | 7.07 | 10.0 | 13.69 |
| filter_core_per_1k_words | 1.59 | 3.51 | 5.7 |
| filter_words_per_1k_words | 7.76 | 11.28 | 15.04 |
| dialogue_word_pct | 8.55 | 26.18 | 53.22 |
| pct_one_sentence_paragraphs | 11.76 | 20.16 | 31.03 |
| paragraph_words.mean | 26.83 | 34.97 | 47.05 |
| punctuation_per_1k_words.em_dash | 1.79 | 3.67 | 6.4 |
| punctuation_per_1k_words.semicolon | 0.0 | 0.45 | 1.34 |
| conjunction_openers_total_pct | 3.34 | 5.8 | 8.13 |
| sttr_1000 | 0.4075 | 0.43 | 0.457 |
| contractions_per_1k_dialogue_words | 40.28 | 62.09 | 83.08 |
| similes_per_1k_words | 0.36 | 1.5 | 2.69 |
| exclamations_per_1k_words | 0.0 | 1.57 | 4.06 |
| dialogue_tag_distribution_pct.said_asked | 30.77 | 46.67 | 70.0 |
| dialogue_tag_distribution_pct.action_beat | 7.41 | 18.66 | 31.25 |
| dialogue_tag_distribution_pct.untagged | 6.67 | 26.44 | 40.48 |
| italic_spans_per_1k_words | 0.0 | 1.8 | 4.29 |
| mean_adjacent_length_delta | 5.99 | 6.91 | 8.17 |
| dialogue_line_words.mean | 9.86 | 16.03 | 26.79 |
| dialogue_line_words.median | 6 | 8.0 | 13.5 |
| pct_dialogue_lines_le5_words | 21.57 | 34.5 | 46.67 |
| pct_dialogue_lines_ge15_words | 18.67 | 32.17 | 47.06 |
| dialogue_lines_question_pct | 20.69 | 33.33 | 43.9 |
| short_volley_runs_per_10k_words | 0.0 | 0.0 | 3.19 |
| comeback_toppers_per_10k_words | 0.0 | 0.0 | 6.23 |
| devices_per_10k_words.the_way_comparison | 0.0 | 0.0 | 3.58 |
| devices_per_10k_words.which_was_sting | 0.0 | 0.0 | 0.0 |
| devices_per_10k_words.anaphora_fragment_triple | 0.0 | 0.0 | 0.0 |
| devices_per_10k_words.polysyndeton_chain | 0.0 | 0.0 | 6.48 |
| devices_per_10k_words.italic_only_paragraph | 0.0 | 0.0 | 11.62 |
| devices_per_10k_words.two_short_sentence_close | 0.0 | 0.0 | 4.99 |
| devices_per_10k_words.narrator_explains_subtext | 0.0 | 0.0 | 0.0 |
| devices_per_10k_words.not_x_but_y | 0.0 | 0.0 | 0.0 |
| weak_intensifiers_narration_per_1k | 1.63 | 3.5 | 6.31 |
| weak_intensifiers_dialogue_per_1k | 0.0 | 5.28 | 11.03 |
| redundant_modifiers_per_1k | 0.0 | 0.0 | 0.0 |
| filter_constructions_per_1k | 0.0 | 0.33 | 0.87 |
| felt_plus_emotion_per_1k | 0.0 | 0.0 | 0.0 |
| of_chains_per_1k | 0.0 | 0.0 | 0.34 |
| generic_verbs_per_1k | 2.27 | 4.09 | 6.49 |
| weak_paragraph_endings_pct | 10.0 | 15.35 | 21.43 |
| nonvisual_senses_count | 2 | 3.0 | 4 |
| named_emotion_per_1k | 0.0 | 0.0 | 0.62 |
| it_seemed_per_1k | 0.0 | 0.0 | 0.43 |
| rationed_ai_words_per_1k | 0.0 | 0.0 | 0.31 |
| participle_pileups_per_1k | 0.0 | 0.0 | 0.74 |
| participle_openers_per_1k | 0.0 | 0.4 | 1.6 |

## 6. Device ledger (signature moves per 10k words, whole corpus)

These are the voice's recognisable moves. Each is fine in its place; a draft that uses any of them far above the books' rate reads as a template. The audit flags anything above the chapter p90.

| Device | per 10k words |
|---|---|
| the_way_comparison | 0.66 |
| which_was_sting | 0.09 |
| anaphora_fragment_triple | 0.45 |
| polysyndeton_chain | 1.57 |
| italic_only_paragraph | 5.06 |
| two_short_sentence_close | 0.0 |
| narrator_explains_subtext | 0.12 |
| not_x_but_y | 0.42 |

## 7. Line craft (specificity, distance, modifiers, endings, senses)

| Measure | Whole corpus |
|---|---|
| weak_intensifiers_narration_per_1k | 3.71 |
| weak_intensifiers_dialogue_per_1k | 6.09 |
| redundant_modifiers_per_1k | 0.04 |
| filter_constructions_per_1k | 0.38 |
| felt_plus_emotion_per_1k | 0.04 |
| of_chains_per_1k | 0.08 |
| generic_verbs_per_1k | 4.24 |
| weak_paragraph_endings_pct | 15.6 |
| named_emotion_per_1k | 0.2 |
| it_seemed_per_1k | 0.11 |
| rationed_ai_words_per_1k | 0.08 |
| participle_pileups_per_1k | 0.27 |
| participle_openers_per_1k | 0.58 |

Weak intensifiers = very/really/just/slightly/suddenly/quite/somewhat/rather/totally/utterly/truly/extremely/incredibly. Weak paragraph ending = last word is a function word (it, of, to, up, there, them…) or an -ly adverb. Every source chapter uses at least two non-visual senses (sound, smell, touch/temperature, taste).

## Method notes

- Text comes from the EPUB spine (chapters, prologue, epilogue only; front matter, maps, teaser excluded). `<em>` is kept as `*italics*`.
- Sentences split on terminal punctuation followed by a capital or opening quote; abbreviations and ellipses protected. Dialogue sentences count as sentences, so fragments include short spoken lines.
- Dialogue = text inside quotation marks. A dialogue paragraph is *said/asked* if its narration contains said/asked, *other speech verb* if it contains another speech verb, *action beat* if it has 2+ narration words and no speech verb, *untagged* otherwise.
- Verbs and sensory adjectives use stdlib heuristics (past-tense morphology + irregular list; curated sensory lexicon). Treat their rankings as reliable and their absolute counts as approximate.
- `-ly` adverbs exclude a list of common -ly non-adverbs (family, only, friendly, ugly…).
