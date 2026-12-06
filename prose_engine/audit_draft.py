#!/usr/bin/env python3
"""Score a draft against the Night Angel stylometric baseline.

Usage:
    python3 prose_engine/audit_draft.py DRAFT.md [DRAFT2.txt ...]
            [--baseline prose_engine/01_stylometric_baseline.json]
            [--json] [--min-score 70] [--register retrospective]

What it does
  1. Measures the draft with the same code that built the baseline
     (analyze_metrics.compute_metrics), so numbers are comparable.
  2. Scores each metric against the baseline's chapter-level band (p10–p90
     across 140 chapters). Inside the band = 100. Outside, the score falls
     linearly and reaches 0 one band-width beyond the edge. Dialogue shape
     (spoken-line length, clipped-line share, short-volley runs, comeback
     toppers) is scored when the draft has 8+ spoken lines.
  3. Combines the scores with weights into a stylometry score, then blends it
     75/25 with a phrase-cleanliness score (banned AI-isms and "-ly" dialogue
     tags per 1,000 words, plus overused signature devices from the device
     ledger; 4+ per 1k scores 0) into the 0–100 match score.

The score measures surface statistics only. It cannot hear whether people
sound like people. CREATIVE_PARTNER.md covers what it can't.
  4. Lists line-level flags: banned AI-isms, "It wasn't X. It was Y." overuse,
     monotone stretches (5+ sentences of similar length), repeated sentence
     openers, 40+ word sentences, fancy dialogue tags with -ly adverbs.

Exit status is 1 when any file scores below --min-score (default 0 = never),
so the script can gate a pipeline.

Drafts under ~800 words give noisy numbers; the report says so.

A line <!-- set-piece: banter — reason --> declares a set piece (CREATIVE_PARTNER
§3a): up to two comeback toppers and one short-volley run are covered, once per
~3,000 words, and the declaration is printed in the report.

--register retrospective scores a memory passage with the structural checks in
register_retrospective.py (REGISTER_RETROSPECTIVE.md) instead of the baseline
bands; the line-level hygiene still applies.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from analyze_metrics import (LC_PATTERNS, PARTICIPLE_OPEN, PARTICIPLE_TRAIL, QUOTE_RE, WEAK_END_WORDS,  # noqa: E402
                             compute_metrics, device_stats, senses_present, split_sentences, words)
import textio  # noqa: E402
import register_retrospective  # noqa: E402

# metric key -> (label, weight, what to do when high, what to do when low)
SCORED = {
    "burstiness_cv": ("Sentence-length burstiness (CV)", 3,
                      "rhythm is erratic; check for run-ons next to fragments everywhere",
                      "sentences too uniform; mix 2–5 word punches with 18–25 word cumulative lines"),
    "sentence_length.mean": ("Mean sentence length", 3,
                             "sentences too long; split, cut subordinate clauses, end on a short line",
                             "too choppy; let narration breathe with an occasional 20+ word sentence"),
    "pct_fragments_1_5": ("% sentences of 1–5 words", 2,
                          "too many fragments; keep them for impact and spoken volleys",
                          "not enough short punches; add terse reaction lines and one-line verdicts"),
    "pct_long_30_plus": ("% sentences of 30+ words", 1,
                         "too many long sentences; keep 30+ for overload chains and exposition",
                         "no long sentences at all; allow one polysyndetic 'and… and…' line per scene of chaos"),
    "mean_adjacent_length_delta": ("Mean jump between adjacent sentences", 2,
                                   "length swings are extreme", "neighbouring sentences are the same length; vary them"),
    "adverb_ly_per_1k_words": ("-ly adverbs per 1k", 2,
                               "cut -ly adverbs, especially on dialogue tags; use a stronger verb or a beat",
                               "fine — fewer adverbs than baseline is rarely a problem"),
    "filter_core_per_1k_words": ("Core filter words per 1k (felt/saw/heard/noticed/wondered/seemed/realized)", 2,
                                 "too many filter words; render the thing perceived directly",
                                 "fine — but don't contort sentences to avoid 'saw'"),
    "dialogue_word_pct": ("Dialogue share of words (%)", 1,
                          "dialogue-heavy; check the scene isn't talking heads — add blocking and objects",
                          "almost no dialogue; fine for action/exposition, otherwise let people talk"),
    "pct_one_sentence_paragraphs": ("% one-sentence paragraphs", 2,
                                    "over-lineated; merge reaction lines back into their paragraphs",
                                    "paragraphs too blocky; give turns and verdicts their own line"),
    "paragraph_words.mean": ("Mean paragraph length (words)", 2,
                             "paragraphs too long; break at each shift of attention",
                             "paragraphs too thin; let exposition and action build in 3–5 sentence blocks"),
    "punctuation_per_1k_words.em_dash": ("Em-dashes per 1k", 1,
                                         "em-dash overuse (an AI tell); convert most to commas or full stops",
                                         "few interruptions; fine, but em-dashes are the house interruption mark"),
    "punctuation_per_1k_words.semicolon": ("Semicolons per 1k", 1,
                                           "too many semicolons; use a full stop or an em-dash", "fine"),
    "conjunction_openers_total_pct": ("% sentences opening And/But/So/Then", 1,
                                      "conjunction openers becoming a tic", "add an occasional 'But' or 'Then' turn"),
    "sttr_1000": ("Vocabulary variety (STTR)", 1,
                  "vocabulary is ornate; prefer plain, concrete words", "vocabulary repetitive; vary nouns and verbs"),
    "contractions_per_1k_dialogue_words": ("Contractions per 1k dialogue words", 1,
                                           "fine", "dialogue too formal; contract it, roughen it"),
    "similes_per_1k_words": ("Similes per 1k", 1,
                             "simile overload; keep one concrete, homely comparison per beat",
                             "fine — similes are optional"),
    "exclamations_per_1k_words": ("Exclamation marks per 1k", 1,
                                  "too many exclamations; flatten narration", "fine"),
    "dialogue_tag_distribution_pct.said_asked": ("% dialogue paras tagged said/asked", 1,
                                                 "over-tagged; drop tags where the speaker is obvious",
                                                 "using fancy tags or beats for everything; 'said' is the default"),
    "italic_spans_per_1k_words": ("Italic spans per 1k", 1,
                                  "too many italics; keep for retorts, refrains, panic", "fine"),
    "dialogue_line_words.mean": ("Mean words per spoken line", 3,
                                 "speeches running long; fine for a confession, otherwise trim",
                                 "dialogue is clipped telegraphese; let people talk in full sentences, ramble, explain, fumble"),
    "pct_dialogue_lines_le5_words": ("% spoken lines of ≤5 words", 2,
                                     "too many clipped lines; 'No.' / 'Liar.' is a spice, not the register",
                                     "fine"),
    "pct_dialogue_lines_ge15_words": ("% spoken lines of 15+ words", 2,
                                      "fine", "almost nobody says a full thought; give people real sentences"),
    "dialogue_lines_question_pct": ("% spoken lines with a question", 1,
                                    "interrogation-heavy; fine for an interrogation",
                                    "people aren't asking each other anything; real talk is full of questions"),
    "short_volley_runs_per_10k_words": ("Short-volley runs per 10k (4+ lines of ≤5 words in a row)", 2,
                                        "screenplay ping-pong; break runs with a longer line or a beat", "fine"),
    "comeback_toppers_per_10k_words": ("Comeback toppers per 10k (short line echoed and flipped)", 3,
                                       "every reply is a comeback; answer the question, miss it, or wander instead",
                                       "fine"),
    "weak_intensifiers_narration_per_1k": ("Weak intensifiers in narration per 1k (very/really/just/suddenly…)", 1,
                                           "cut decorative intensifiers from narration; keep them in a character's mouth or idiom",
                                           "fine"),
    "weak_paragraph_endings_pct": ("% paragraphs ending on a weak word (it/of/them/-ly…)", 2,
                                   "too many paragraphs trail off; land them on a stressed noun, verb or image unless the "
                                   "trailing is deliberate (hesitation, dread)", "fine"),
    "generic_verbs_per_1k": ("Generic verbs per 1k (walked/went/moved/looked/got)", 1,
                             "too many category verbs; where the motion carries character, name the motion", "fine"),
    "filter_constructions_per_1k": ("Filter constructions per 1k (watched as / it felt like / could see the…)", 1,
                                    "put the reader inside the perception; cut the distancing frame", "fine"),
}

DIALOGUE_KEYS = {"dialogue_line_words.mean", "pct_dialogue_lines_le5_words", "pct_dialogue_lines_ge15_words",
                 "dialogue_lines_question_pct", "short_volley_runs_per_10k_words", "comeback_toppers_per_10k_words"}

DEVICE_LABELS = {
    "the_way_comparison": "'the way X…' comparisons",
    "which_was_sting": "', which was…' stings",
    "anaphora_fragment_triple": "triple same-word fragments (\"Couldn't X. Couldn't Y. Couldn't Z.\")",
    "polysyndeton_chain": "'and… and… and…' chains",
    "italic_only_paragraph": "italic-thought paragraphs",
    "two_short_sentence_close": "scenes closing on two short sentences",
    "narrator_explains_subtext": "narrator explaining the subtext (\"There it was.\", \"It wasn't a question\")",
    "not_x_but_y": "'It wasn't X. It was Y.'",
}

LOW_IS_FINE = {"weak_intensifiers_narration_per_1k", "weak_paragraph_endings_pct", "generic_verbs_per_1k",
               "filter_constructions_per_1k", "pct_dialogue_lines_le5_words", "short_volley_runs_per_10k_words", "comeback_toppers_per_10k_words",
               "adverb_ly_per_1k_words", "filter_core_per_1k_words", "punctuation_per_1k_words.semicolon",
               "similes_per_1k_words", "exclamations_per_1k_words", "italic_spans_per_1k_words",
               "punctuation_per_1k_words.em_dash"}
HIGH_IS_FINE = {"contractions_per_1k_dialogue_words", "pct_dialogue_lines_ge15_words"}

BANNED = [
    (r"breath (?:he|she|they|I) (?:didn't|did not) know", "the 'breath they didn't know they were holding' cliché"),
    (r"\bsomething shifted\b", "'something shifted'"),
    (r"\b(?:a|one) beat\b(?! (?:cop|up|him|her))", "'a beat' as a pause"),
    (r"\bsymphon(?:y|ies)\b", "'symphony'"),
    (r"\btapestry of\b", "'tapestry of' (figurative)"),
    (r"\ba (?:mix|mixture) of\b", "'a mix of [emotions]'"),
    (r"\borbs?\b", "'orbs' for eyes"),
    (r"\bdelv(?:e|ed|es|ing)\b", "'delve'"),
    (r"\bresonat(?:e|ed|es|ing)\b", "'resonate'"),
    (r"\bnavigat(?:e|ed|es|ing)\b(?! (?:the|a) (?:river|channel|ship|boat))", "'navigate' (figurative)"),
    (r"\btestament to\b", "'a testament to'"),
    (r"\bpalpable\b", "'palpable'"),
    (r"\bvisceral\b", "'visceral'"),
    (r"\bthe weight of (?:it all|everything|his|her|their|the world|what|unspoken)", "'the weight of [abstraction]'"),
    (r"\bjaw (?:tighten(?:ed|ing)|clench(?:ed|ing)|set)\b", "'jaw tightened/clenched'"),
    (r"\bin that moment\b", "'in that moment'"),
    (r"\b(?:barely|only) above a whisper\b", "'barely above a whisper'"),
    (r"\bsent (?:a )?shivers? down\b", "'sent shivers down'"),
    (r"\b(?:unspoken|silent) (?:understanding|promise|question)\b", "'unspoken understanding/promise'"),
    (r"\bunspoken\b(?! (?:understanding|promise|question))", "'unspoken' (0 uses in 330k words of the books)"),
    (r"\b(?:a|the) (?:dance|ballet) of\b", "'a dance of'"),
    (r"\bintricate\b", "'intricate'"),
    (r"\bkaleidoscope\b", "'kaleidoscope'"),
    (r"\bethereal\b", "'ethereal'"),
    (r"\bnestled\b", "'nestled'"),
    (r"\b(?:heart|chest) (?:swelled|tightened)\b", "'heart swelled / chest tightened'"),
    (r"\bprocess(?:ed|ing)? (?:it|this|that|what|the|his|her)\b", "therapy verb 'process'"),
    (r"\bfelt seen\b|\bholding space\b|\bboundaries\b|\bvalidat(?:e|ed|ion)\b|\btrauma\b", "therapy vocabulary"),
    (r"\bminutes? (?:that )?felt like hours\b|\bstretched (?:into|like) an eternity\b", "time-stretch cliché"),
    (r"\bloud (?:in|against) the silence\b|\bdeafening silence\b|\bsilence (?:hung|stretched)\b", "silence cliché"),
    (r"\b(?:if|as) (?:only )?to (?:say|prove)\b", "'as if to say'"),
]

FANCY_TAG = re.compile(r"[”\"],? (?:he|she|they|I|[A-Z][a-z]+) (?:said|asked|replied|whispered|murmured|added) "
                       r"\w+ly\b|\b(?:said|asked|replied|whispered|murmured) \w+ly[,.]")


def get(m: dict, key: str):
    v = m
    for part in key.split("."):
        v = v.get(part, 0) if isinstance(v, dict) else 0
    return v


def score_metric(value: float, band: dict, key: str) -> tuple[float, str]:
    lo, hi = band["p10"], band["p90"]
    width = max(hi - lo, 1e-9)
    if lo <= value <= hi:
        return 100.0, "in band"
    if value < lo:
        if key in LOW_IS_FINE:
            return 100.0, "below band (fine)"
        return max(0.0, 100.0 * (1 - (lo - value) / width)), "LOW"
    if key in HIGH_IS_FINE:
        return 100.0, "above band (fine)"
    return max(0.0, 100.0 * (1 - (value - hi) / width)), "HIGH"


def line_flags(text: str) -> list[str]:
    flags = []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        low = line.replace("’", "'")
        for pat, label in BANNED:
            for m in re.finditer(pat, low, re.I):
                flags.append(f"L{i}: banned phrase {label}: “…{line[max(0, m.start() - 30):m.end() + 30].strip()}…”")
        if FANCY_TAG.search(line):
            flags.append(f"L{i}: dialogue tag + -ly adverb (use 'said' and a beat): “{line.strip()[:90]}…”")
    # line craft: every instance of the zero-tolerance patterns, with line numbers
    lc_labels = {"redundant_modifiers": "redundant modifier", "felt_plus_emotion": "'felt + emotion' (show the symptom)",
                 "filter_constructions": "distancing filter construction", "of_chains": "'of the X of the Y' clutter"}
    for i, line in enumerate(lines, 1):
        low = line.replace("’", "'")
        for key, label in lc_labels.items():
            for m in re.finditer(LC_PATTERNS[key], low, re.I):
                flags.append(f"L{i}: {label}: “…{line[max(0, m.start() - 25):m.end() + 25].strip()}…”")
        narr = QUOTE_RE.sub(" ", low)
        for m in re.finditer(LC_PATTERNS["weak_intensifiers"], narr, re.I):
            flags.append(f"L{i}: intensifier in narration '{m.group(0)}' — keep only if it's the POV's idiom")
        for m in re.finditer(LC_PATTERNS["named_emotion"], narr, re.I):
            flags.append(f"L{i}: named emotion '{m.group(0)}' (books: about 1 per 5,000 words) — keep only if naming it does "
                         "work (denial, irony, the POV's own blunt word); otherwise show the behavior")
        for m in re.finditer(LC_PATTERNS["it_seemed"], narr, re.I):
            flags.append(f"L{i}: 'it seemed' — fine for real uncertainty; if the POV can perceive it, put it on the page directly")
        for m in re.finditer(LC_PATTERNS["rationed_ai_words"], low, re.I):
            flags.append(f"L{i}: rationed word '{m.group(0)}' (books: ~2 per 100k, literal only) — "
                         "literal use is fine once; figurative use is an AI tic")
    # sentence-level checks
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    sents = [s for p in paras for s in split_sentences(re.sub(r"\s+", " ", p))]
    lens = [len(words(s)) for s in sents]
    not_x = sum(1 for a, b in zip(sents, sents[1:])
                if re.match(r"(It|This|That|He|She|They)(?: was|'s|’s) not\b|(It|This|That) (?:wasn't|isn't|wasn’t|isn’t)\b", a)
                and re.match(r"(It|This|That|He|She|They)(?: was|'s|’s| is)\b", b))
    n_words = sum(lens) or 1
    if not_x:
        flags.append(f"'It wasn't X. It was Y.' used {not_x}× (baseline ≈4.5 per 100k words, about one per 20k; "
                     "allowed once, at a chapter's peak recognition — never as a paragraph tic)")
    i = 0
    while i < len(lens) - 4:
        window = lens[i:i + 5]
        if max(window) - min(window) <= 4 and st.mean(window) > 6:
            flags.append(f"Monotone stretch at sentence {i + 1}: lengths {window} — break with a fragment or a long line")
            i += 5
        else:
            i += 1
    openers = 0
    for j, s in enumerate(sents):
        if len(PARTICIPLE_TRAIL.findall(s)) >= 2:
            flags.append(f"Participle pile-up at sentence {j + 1}: “{s[:80]}…” (books: about 1 per 3,700 words) — "
                         "give one of the actions its own verb or sentence")
        if PARTICIPLE_OPEN.match(s.lstrip("“\"'*")):
            openers += 1
    if openers > max(2, round(1.6 * n_words / 1000)):
        flags.append(f"{openers} sentences open on an -ing phrase ('Turning, he…'); the books' ceiling is about 1.6 per "
                     "1,000 words — recast some as plain subject-verb")
    for j, s in enumerate(sents):
        if lens[j] >= 40:
            flags.append(f"40+ word sentence ({lens[j]}w) at sentence {j + 1}: “{s[:70]}…” — fine only as an overload chain")
    run, prev = 1, None
    for j, s in enumerate(sents):
        w = words(s)
        first = w[0] if w else ""
        run = run + 1 if first == prev else 1
        if run == 3:
            flags.append(f"Three sentences in a row open with “{first}” (sentence {j - 1}) — vary the openers")
        prev = first
    return flags


def audit(path: Path, baseline: dict) -> dict:
    chapters = textio.load(path)
    paras = [p for _, ps in chapters for p in ps]
    text = path.read_text(encoding="utf-8", errors="replace") if path.suffix.lower() != ".epub" else "\n\n".join(paras)
    # declared set pieces (CREATIVE_PARTNER §3a): <!-- set-piece: banter — reason -->
    set_pieces = re.findall(r"<!--\s*set-piece:\s*(.*?)\s*-->", text, re.I)
    paras = [p for p in paras if not re.fullmatch(r"<!--.*?-->", p.strip())]
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    m = compute_metrics(paras, detail=False)
    sp_notes = []
    if set_pieces:
        # one banter duel earns up to 2 comeback toppers and 1 short-volley run beyond the budget
        n_sp = len(set_pieces)
        for key, per_piece in (("comeback_toppers_per_10k_words", 2), ("short_volley_runs_per_10k_words", 1)):
            raw = m.get(key, 0) or 0
            count = round(raw * m["words"] / 10000.0)
            allowed = min(count, per_piece * n_sp)
            m[key] = round(10000.0 * (count - allowed) / max(1, m["words"]), 2)
            sp_notes.append(f"{key.split('_per')[0].replace('_', ' ')}: {count} in draft, {allowed} covered by the set piece")
    # section breaks (---, ***, * * *, #) for the scene-close device count
    breaks, k = [], -1
    for block in re.split(r"\n\s*\n", text):
        b = block.strip()
        if not b:
            continue
        if re.fullmatch(r"(?:-{3,}|\*{3,}|(?:\* ){2,}\*|#+.*)", b):
            if k >= 0:
                breaks.append(k)
            continue
        if re.fullmatch(r"[\W\d]+", b):
            continue
        k += 1
    dev = device_stats(paras, breaks)
    # per-scene sensory friction (sections split on the same breaks)
    scenes, start = [], 0
    for b in breaks + [len(paras) - 1]:
        if b >= start:
            scenes.append(paras[start:b + 1])
            start = b + 1
    scene_senses = []
    for n_scene, sc in enumerate(scenes, 1):
        found = senses_present("\n\n".join(sc))
        scene_senses.append({"scene": n_scene, "nonvisual_senses": found})
    weak_ends = []
    for para in paras:
        ss = split_sentences(para)
        if ss and words(ss[-1]):
            last = words(ss[-1])[-1].lower()
            if last in WEAK_END_WORDS or (last.endswith("ly") and len(last) > 4):
                weak_ends.append(ss[-1][-60:])
    n_dlg_lines = m["dialogue_line_words"].get("n", 0) if m.get("dialogue_line_words") else 0
    bands = baseline["chapter_bands"]
    rows, total_w, total = [], 0, 0.0
    for key, (label, weight, hi_fix, lo_fix) in SCORED.items():
        band = bands.get(key)
        if not band:
            continue
        val = get(m, key)
        if key.startswith("dialogue_tag_distribution") and m["dialogue_paragraph_pct"] == 0:
            continue
        if key in DIALOGUE_KEYS and n_dlg_lines < 8:
            continue  # too little dialogue to judge its shape
        if key == "sttr_1000" and m["words"] < 1000:
            continue  # TTR is length-dependent; not comparable below one 1,000-word window
        sc, status = score_metric(val, band, key)
        fix = hi_fix if status == "HIGH" else lo_fix if status == "LOW" else ""
        rows.append({"metric": key, "label": label, "value": val, "p10": band["p10"], "median": band["median"],
                     "p90": band["p90"], "score": round(sc, 1), "status": status, "fix": fix, "weight": weight})
        total += sc * weight
        total_w += weight
    metric_score = round(total / total_w, 1) if total_w else 0.0
    flags = line_flags(text)
    for sp in set_pieces:
        if not re.search(r"[—–-]\s*\S+.*\S", sp):
            flags.append(f"Set piece declared without a reason (“{sp}”): write <!-- set-piece: banter — why this scene "
                         "earns it -->")
    if len(set_pieces) > max(1, m["words"] // 3000):
        flags.append(f"{len(set_pieces)} set pieces declared in {m['words']} words: the allowance is one per ~3,000 words")
    for sc in scene_senses:
        if len(sc["nonvisual_senses"]) < 2:
            got = ", ".join(f"{k}: {'/'.join(v[:3])}" for k, v in sc["nonvisual_senses"].items()) or "none"
            flags.append(f"Scene {sc['scene']}: fewer than two non-visual senses ({got}) — anchor it in sound, smell, "
                         "touch/temperature or taste (every source chapter has 2+). Lexicon is rough: confirm by reading.")
    corpus_dev = baseline["corpus"].get("devices_per_10k_words", {})
    ledger = []
    for dk, rate in dev["devices_per_10k_words"].items():
        band = bands.get(f"devices_per_10k_words.{dk}", {})
        cap = max(band.get("p90", 0) or 0, 2 * corpus_dev.get(dk, 0), 10000.0 / max(m["words"], 1))  # allow one use
        if dk == "narrator_explains_subtext":  # loosened: 2 per ~3,000 words (CREATIVE_PARTNER §3)
            cap = max(cap, 10000.0 * max(2, m["words"] / 1500) / max(m["words"], 1))
        cnt = dev["device_counts"][dk]
        over = rate > cap and cnt >= 2
        ledger.append({"device": dk, "count": cnt, "per_10k": rate, "books_per_10k": corpus_dev.get(dk, 0),
                       "over_budget": over})
        if over:
            flags.append(f"Device overuse: {DEVICE_LABELS[dk]} ×{cnt} ({rate}/10k vs books {corpus_dev.get(dk, 0)}/10k) "
                         "— the move has become a template; keep the best one, rewrite the rest differently")
    banned_hits = sum(1 for f in flags if "banned phrase" in f or "-ly adverb" in f or "Device overuse" in f
                      or "redundant modifier" in f or "'felt + emotion'" in f)
    per_k = 1000.0 * banned_hits / max(1, m["words"])
    cleanliness = round(max(0.0, 100.0 - 25.0 * per_k), 1)  # 4 hits per 1k words = 0
    overall = round(0.75 * metric_score + 0.25 * cleanliness, 1)
    return {"file": str(path), "words": m["words"], "score": overall, "metric_score": metric_score,
            "phrase_cleanliness": cleanliness, "banned_hits": banned_hits, "metrics": rows,
            "filter_core_per_500_words": m["filter_core_per_500_words"], "flags": flags, "device_ledger": ledger,
            "scene_senses": scene_senses, "weak_paragraph_endings": weak_ends,
            "set_pieces": set_pieces, "set_piece_notes": sp_notes,
            "short_sample": m["words"] < 800}


def audit_register(path: Path, baseline: dict, register: str) -> dict:
    """Score a passage in a non-baseline register (see REGISTER_RETROSPECTIVE.md).

    The baseline bands are skipped. The line-level hygiene (banned AI-isms, felt+emotion,
    redundant modifiers, of-chains) still applies, but the flags that police the Night Angel
    rhythm (40+ word sentences, 'not X but Y' frequency, monotone stretches) are dropped.
    """
    base = audit(path, baseline)
    text = path.read_text(encoding="utf-8", errors="replace")
    reg = register_retrospective.check(text)
    keep = [f for f in base["flags"] if not f.startswith(("40+ word sentence", "Monotone stretch", "'It wasn't X"))
            and "Device overuse" not in f and not f.startswith("Scene ")]
    hits = sum(1 for f in keep if "banned phrase" in f or "-ly adverb" in f or "redundant modifier" in f
               or "'felt + emotion'" in f)
    clean = round(max(0.0, 100.0 - 25.0 * 1000.0 * hits / max(1, base["words"])), 1)
    overall = round(0.75 * reg["structure_score"] + 0.25 * clean, 1)
    return {"file": str(path), "register": register, "words": base["words"], "score": overall,
            "structure_score": reg["structure_score"], "phrase_cleanliness": clean, "banned_hits": hits,
            "checks": reg["checks"], "mean_sentence": reg["mean_sentence"], "flags": keep,
            "baseline_score_for_reference": base["score"]}


def print_register_report(r: dict) -> None:
    print(f"\n=== {r['file']} — {r['words']:,} words — register: {r['register']} ===")
    g = ("A — the register's moves are all there" if r["score"] >= 90 else "B — close; fix the failed checks"
         if r["score"] >= 75 else "C — drifting toward summary or toward the baseline rhythm" if r["score"] >= 60
         else "D — not in the register; reread REGISTER_RETROSPECTIVE.md")
    print(f"REGISTER SCORE: {r['score']}/100  ->  {g}")
    print(f"  (structure {r['structure_score']} × 0.75  +  phrase cleanliness {r['phrase_cleanliness']} × 0.25; "
          f"{r['banned_hits']} banned-phrase hits)")
    print(f"  Night Angel baseline score, for reference only: {r['baseline_score_for_reference']} "
          "(this register is expected to fail the baseline's rhythm bands)\n")
    for c in r["checks"]:
        print(f"  {'ok' if c['pass'] else '! '} {c['label']}  [{c['detail']}]")
    fails = [c for c in r["checks"] if not c["pass"]]
    if fails:
        print("\nFIXES:")
        for c in fails:
            print(f"  - {c['label']}: {c['advice']}")
    if r["flags"]:
        print(f"\nLINE FLAGS ({len(r['flags'])}):")
        for f in r["flags"][:40]:
            print(f"  - {f}")
    else:
        print("\nLINE FLAGS: none")


def grade(score: float) -> str:
    return ("A — reads as the baseline voice" if score >= 90 else "B — close; fix the flagged metrics" if score >= 80
            else "C — recognisable but drifting" if score >= 65 else "D — off-voice; revise against STYLE_BIBLE.md")


def print_report(r: dict) -> None:
    print(f"\n=== {r['file']} — {r['words']:,} words ===")
    if r["short_sample"]:
        print("(under 800 words: treat the numbers as rough)")
    print(f"MATCH SCORE: {r['score']}/100  ->  {grade(r['score'])}")
    print(f"  (stylometry {r['metric_score']} × 0.75  +  phrase cleanliness {r['phrase_cleanliness']} × 0.25; "
          f"{r['banned_hits']} banned-phrase/tag hits)\n")
    if r.get("set_pieces"):
        print("SET PIECES DECLARED: " + " | ".join(r["set_pieces"]))
        for n in r["set_piece_notes"]:
            print(f"  ({n})")
        print()
    print(f"{'metric':<58}{'draft':>9}{'band p10–p90':>18}{'score':>7}")
    for row in sorted(r["metrics"], key=lambda x: x["score"]):
        band = f"{row['p10']}–{row['p90']}"
        mark = "  " if row["score"] >= 100 else "! "
        print(f"{mark}{row['label'][:56]:<56}{row['value']:>9}{band:>18}{row['score']:>7.0f}")
    fixes = [row for row in r["metrics"] if row["fix"]]
    if fixes:
        print("\nFIXES (worst first):")
        for row in sorted(fixes, key=lambda x: x["score"]):
            print(f"  - {row['label']}: {row['fix']}")
    used = [d for d in r["device_ledger"] if d["count"]]
    if used:
        print("\nDEVICE LEDGER (count in draft · per 10k · books per 10k):")
        for d in used:
            mark = "! " if d["over_budget"] else "  "
            print(f"  {mark}{DEVICE_LABELS[d['device']]}: {d['count']} · {d['per_10k']} · {d['books_per_10k']}")
    print("\nSENSES BY SCENE (non-visual words found):")
    for sc in r["scene_senses"]:
        got = "; ".join(f"{k}: {', '.join(v[:4])}" for k, v in sc["nonvisual_senses"].items()) or "none"
        print(f"  scene {sc['scene']}: {got}")
    if r["weak_paragraph_endings"]:
        print(f"\nPARAGRAPHS ENDING ON A WEAK WORD ({len(r['weak_paragraph_endings'])}) — fine if the trailing is meant:")
        for e in r["weak_paragraph_endings"][:12]:
            print(f"  …{e}")
    print(f"\nCore filter words per 500 words: {r['filter_core_per_500_words']} (baseline 1.81; cap 2.5)")
    if r["flags"]:
        print(f"\nLINE FLAGS ({len(r['flags'])}):")
        for f in r["flags"][:60]:
            print(f"  - {f}")
        if len(r["flags"]) > 60:
            print(f"  … {len(r['flags']) - 60} more (use --json for all)")
    else:
        print("\nLINE FLAGS: none")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drafts", nargs="+")
    ap.add_argument("--baseline", default=str(HERE / "01_stylometric_baseline.json"))
    ap.add_argument("--json", action="store_true", help="print machine-readable JSON instead of the report")
    ap.add_argument("--min-score", type=float, default=0.0, help="exit 1 if any draft scores below this")
    ap.add_argument("--register", choices=["baseline", "retrospective"], default="baseline",
                    help="'retrospective' scores a memory/summary passage with REGISTER_RETROSPECTIVE.md's "
                         "structural checks instead of the baseline bands")
    args = ap.parse_args()
    baseline = json.loads(Path(args.baseline).read_text())
    if args.register == "baseline":
        results = [audit(Path(d), baseline) for d in args.drafts]
    else:
        results = [audit_register(Path(d), baseline, args.register) for d in args.drafts]
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            (print_report if args.register == "baseline" else print_register_report)(r)
    if any(r["score"] < args.min_score for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
