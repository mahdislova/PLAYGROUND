#!/usr/bin/env python3
"""Phase 1: quantitative stylometry for the prose engine (stdlib only).

Usage:
    python3 prose_engine/analyze_metrics.py [INPUT ...] [--out DIR]

INPUT may be files (.txt, .md, .epub) or directories. With no input it reads
./manuscripts/ and, if that holds nothing, the two Night Angel EPUBs in the
repository root. Writes 01_stylometric_baseline.json and .md to --out
(default: the directory this script lives in).

The metric functions here are imported by audit_draft.py, so the audit
measures drafts exactly the way the baseline was measured.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics as st
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import textio  # noqa: E402

# --------------------------------------------------------------------------
# Lexicons
# --------------------------------------------------------------------------
STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be because been before being below between both but by
can can't cannot could couldn't did didn't do does doesn't doing don't down during each few for from further had hadn't has
hasn't have haven't having he he'd he'll he's her here here's hers herself him himself his how how's i i'd i'll i'm i've if in
into is isn't it it's its itself let's me more most mustn't my myself no nor not of off on once only or other ought our ours
ourselves out over own same shan't she she'd she'll she's should shouldn't so some such than that that's the their theirs them
themselves then there there's these they they'd they'll they're they've this those through to too under until up very was
wasn't we we'd we'll we're we've were weren't what what's when when's where where's which while who who's whom why why's with
won't would wouldn't you you'd you'll you're you've your yours yourself yourselves just now still even back like one two
""".split())

FILTER_WORDS = ["felt", "feel", "feels", "feeling", "saw", "see", "sees", "heard", "hear", "hears", "noticed", "notice",
                "wondered", "wonder", "seemed", "seem", "seems", "realized", "realize", "realised", "watched", "knew",
                "thought", "decided", "smelled", "looked"]
FILTER_CORE = ["felt", "saw", "heard", "noticed", "wondered", "seemed", "realized"]

SPEECH_VERBS = set("""said says say asked asks ask replied replies answered answers told tells whispered whispers shouted
shouts yelled yells muttered mutters murmured murmurs called calls cried cries snapped snaps growled growls hissed hisses
breathed breathes added adds continued continues demanded demands insisted insists repeated repeats began begins sighed
laughed grunted barked roared screamed protested agreed admitted explained suggested offered warned ordered begged pleaded
interrupted finished conceded corrected echoed mumbled stammered spat drawled""".split())

LY_NOT_ADVERBS = set("""only family early likely daily lonely ugly holy belly bully jelly rally reply supply apply ally
fly july italy lily silly chilly hilly folly melancholy sly wily friendly lovely lively deadly costly kindly
ghastly manly elderly orderly cowardly scholarly courtly comely homely unruly surly burly curly gangly grisly
oily woolly sickly portly stately unlikely unholy jolly assembly anomaly monopoly multiply comply imply rely
reply bodily lilly kelly sally""".split())

IRREGULAR_PAST = set("""was were had did said made went took came saw knew got gave found thought told became left felt
put brought began kept held stood heard let meant set met ran paid sat spoke lay led read grew lost fell sent built
understood drew broke spent cut rose drove bought wore chose sought threw caught dealt won forgot shook hung struck
slid swung bit hid fought flung split spun sprang strode swept wept slept crept bent lit shot bled fed fled ground
dug stuck sank stank swam rang sang tore woke froze stole rode wrote shone bound wound clung slung stung wrung
flew blew beat burst cast hit hurt quit shut spread thrust bore swore bade forgave arose""".split())
ED_NOT_VERBS = set("""red bed need hundred sacred naked wicked ragged rugged shred seed speed feed bleed breed indeed
creed greed weed reed shed sled bred wed embed ground""".split())

SENSORY = {
    "sight": """dark black white red gray grey pale bright dim shadowed glowing golden silver crimson blue green brown
yellow blond blonde violet purple scarlet dull shining gleaming glittering black-clad luminous radiant murky hazy faint
vivid shimmering pallid bloodshot blind visible invisible translucent opaque""".split(),
    "sound": """loud quiet silent soft hoarse low shrill harsh muffled ringing deafening hushed raspy rough thunderous
echoing hollow""".split(),
    "touch": """cold warm hot cool wet dry rough smooth sharp sticky slick slippery soft heavy thick thin
damp clammy icy burning numb tender sore raw coarse greasy gritty slimy frozen searing wiry callused calloused""".split(),
    "smell_taste": """sour sweet bitter salty rancid acrid fetid rotten foul stale fragrant musky pungent coppery
metallic putrid smoky spicy savory bland rank""".split(),
    "body_pain": """bloody broken bruised swollen aching wounded torn ragged dead dying sick hungry tired exhausted
filthy dirty""".split(),
}
SENSORY_LOOKUP = {w: sense for sense, words in SENSORY.items() for w in words}

CONTRACTION_RE = re.compile(r"\b\w+(?:'|’)(?:t|s|d|ll|re|ve|m)\b", re.I)
WORD_RE = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")
QUOTE_RE = re.compile(r"“[^”]*”?|\"[^\"]*\"?")
ABBREV = ["Mr.", "Mrs.", "Ms.", "Dr.", "St.", "Lt.", "Gen.", "Capt.", "Sgt.", "Prof.", "vs.", "etc.", "e.g.", "i.e."]


# --------------------------------------------------------------------------
# Tokenisation helpers
# --------------------------------------------------------------------------
def norm(text: str) -> str:
    text = re.sub(r"\.\s\.\s\.", "...", text)  # spaced ellipsis ". . ."
    return text.replace("’", "'").replace("‘", "'")


def split_sentences(para: str) -> list[str]:
    p = re.sub(r"\.\s\.\s\.", "...", para)
    for a in ABBREV:
        p = p.replace(a, a.replace(".", "<DOT>"))
    p = p.replace("...", "<ELL>").replace("…", "<ELL>")
    # break after terminal punctuation (optionally followed by closing quotes/italics) + space + capital/quote
    parts = re.split(r"(?<=[.!?])([”\"'*)]*)\s+(?=[“\"'*(]?[A-Z0-9])", p)
    sents, buf = [], ""
    for i, part in enumerate(parts):
        if i % 2 == 0:
            buf += part
        else:
            buf += part
            sents.append(buf)
            buf = ""
    if buf.strip():
        sents.append(buf)
    out = []
    for s in sents:
        s = s.replace("<DOT>", ".").replace("<ELL>", "...").strip()
        if WORD_RE.search(s):
            out.append(s)
    return out


def words(text: str) -> list[str]:
    return WORD_RE.findall(norm(text))


def pct(n: float, d: float) -> float:
    return round(100.0 * n / d, 2) if d else 0.0


def per_k(n: float, d: float) -> float:
    return round(1000.0 * n / d, 2) if d else 0.0


def dist_summary(values: list[float]) -> dict:
    if not values:
        return {}
    v = sorted(values)
    q = lambda f: v[min(len(v) - 1, int(round(f * (len(v) - 1))))]  # noqa: E731
    return {"n": len(v), "mean": round(st.mean(v), 2), "median": round(st.median(v), 2),
            "stdev": round(st.pstdev(v), 2), "p10": q(0.10), "p25": q(0.25), "p75": q(0.75),
            "p90": q(0.90), "min": v[0], "max": v[-1]}


def split_dialogue(para: str) -> tuple[str, str]:
    """Return (dialogue_text, narration_text) for a paragraph."""
    dlg = " ".join(QUOTE_RE.findall(para))
    nar = QUOTE_RE.sub(" ", para)
    return dlg, nar


DLG_STOP = set("""the a an i you it to of and is that he she was in my your me not no be do don't it's i'm what
""".split())


def _content(u: str) -> set:
    return {w.lower().strip(".,?!—…*'\"") for w in u.split()} - DLG_STOP - {""}


def dialogue_line_stats(paragraphs: list[str]) -> dict:
    """Spoken-line shape: length per dialogue paragraph, short-volley runs, comeback toppers."""
    seq = []  # (paragraph index, utterance text)
    for i, para in enumerate(paragraphs):
        u = " ".join(QUOTE_RE.findall(para)).replace("“", "").replace("”", "").replace('"', "")
        if u.strip():
            seq.append((i, u))
    lens = [len(words(u)) for _, u in seq]
    runs = cur = 0
    prev = -2
    for (i, u), n in zip(seq, lens):
        if n <= 5:
            cur = cur + 1 if i == prev + 1 else 1
            if cur == 4:
                runs += 1
        else:
            cur = 0
        prev = i
    toppers = sum(1 for (i, a), (j, b) in zip(seq, seq[1:])
                  if j == i + 1 and len(words(a)) <= 6 and len(words(b)) <= 6 and _content(a) & _content(b))
    n_words = sum(len(words(p)) for p in paragraphs) or 1
    nl = len(lens) or 1
    return {
        "dialogue_line_words": dist_summary(lens),
        "pct_dialogue_lines_le5_words": pct(sum(1 for n in lens if n <= 5), nl),
        "pct_dialogue_lines_ge15_words": pct(sum(1 for n in lens if n >= 15), nl),
        "dialogue_lines_question_pct": pct(sum(1 for _, u in seq if "?" in u), nl),
        "short_volley_runs_per_10k_words": round(10000.0 * runs / n_words, 2),
        "comeback_toppers_per_10k_words": round(10000.0 * toppers / n_words, 2),
    }


DEVICES = {
    # signature moves that turn into a template when overused; rates per 10k words
    "the_way_comparison": r"\bthe way (?:you|a|an|people|men|women|he|she|they|big|one|someone|somebody|shops)\b",
    "which_was_sting": r", which was (?:worse|exactly|the|what|a|all|why)\b",
    "anaphora_fragment_triple": None,   # 3 consecutive sentences, same first word, each <= 4 words
    "polysyndeton_chain": None,         # one sentence with 4+ " and "
    "italic_only_paragraph": None,      # whole paragraph is an italic thought
    "two_short_sentence_close": None,   # section/scene ends on two sentences of <= 8 words
    "narrator_explains_subtext": r"\b(?:There it was|It wasn't a question|wasn't a question, so|didn't answer it|which was the point|"
                                 r"she'd been waiting for (?:it|that)|he'd been waiting for (?:it|that))\b",
    "not_x_but_y": r"\b(?:It|This|That) (?:wasn't|was not|isn't)\b[^.?!]{0,60}[.?!] (?:It|This|That) was\b",
}


def device_stats(paragraphs: list[str], section_breaks: list[int] | None = None) -> dict:
    n_words = sum(len(words(p)) for p in paragraphs) or 1
    counts = {k: 0 for k in DEVICES}
    text = "\n\n".join(paragraphs)
    for k, pat in DEVICES.items():
        if pat:
            counts[k] = len(re.findall(pat, norm(text)))
    sents_all = []
    for para in paragraphs:
        ss = split_sentences(para)
        sents_all.extend(ss)
        for s_ in ss:
            if len(re.findall(r"\band\b", s_)) >= 4:
                counts["polysyndeton_chain"] += 1
        if re.fullmatch(r"\*[^*]+\*[.!?]?", para.strip()):
            counts["italic_only_paragraph"] += 1
    for a, b, c in zip(sents_all, sents_all[1:], sents_all[2:]):
        wa, wb, wc = words(a), words(b), words(c)
        if wa and wb and wc and max(len(wa), len(wb), len(wc)) <= 4 and wa[0] == wb[0] == wc[0]:
            counts["anaphora_fragment_triple"] += 1
    ends = section_breaks or []
    ends = sorted(set(ends + [len(paragraphs) - 1]))
    for idx in ends:
        if 0 <= idx < len(paragraphs):
            ss = split_sentences(paragraphs[idx])
            if len(ss) >= 2 and all(len(words(x)) <= 8 for x in ss[-2:]):
                counts["two_short_sentence_close"] += 1
    return {"devices_per_10k_words": {k: round(10000.0 * v / n_words, 2) for k, v in counts.items()},
            "device_counts": counts}


# ---- line craft (specificity, distance, modifiers, endings, senses) ----
LC_PATTERNS = {
    "weak_intensifiers": r"\b(?:very|really|just|slightly|suddenly|quite|somewhat|rather|totally|utterly|truly|extremely|incredibly)\b",
    "redundant_modifiers": r"\b(?:whisper(?:ed|s)? (?:quietly|softly)|shout(?:ed|s)? loudly|yell(?:ed|s)? loudly|clench(?:ed|es)? (?:tightly|hard)|"
                           r"nod(?:ded|s)? (?:his|her|their) head|shrug(?:ged|s)? (?:his|her|their) shoulders|blink(?:ed|s)? (?:his|her|their) eyes|"
                           r"ran quickly|crept quietly|smiled happily|completely (?:destroyed|finished|empty|silent)|totally (?:destroyed|empty)|"
                           r"absolutely (?:certain|sure|essential)|end result|free gift|past history|return(?:ed)? back|rose up|fell down|"
                           r"sank down|lifted up|added (?:in|on) (?:addition|extra))\b",
    "filter_constructions": r"\b(?:watched as|noticed that|realized that|realised that|it felt like|felt as if|felt as though|"
                            r"could see (?:that|the)|could hear (?:the|that)|could feel (?:the|that|his|her)|seemed to be|"
                            r"found (?:himself|herself|themselves) \w+ing)\b",
    "felt_plus_emotion": r"\bfelt (?:so |very |a little |a bit )?(?:anxious|nervous|sad|happy|angry|scared|afraid|frightened|worried|"
                         r"guilty|ashamed|lonely|excited|relieved|confused|overwhelmed|uneasy|calm|hopeful|hopeless)\b",
    "of_chains": r"\bof (?:the|a|an|his|her|their) \w+ of (?:the|a|an|his|her|their)\b",
    "generic_verbs": r"\b(?:walked|went|moved|looked|got)\b",
    # named emotion without "felt" (felt+emotion is above): "was terrified", "grew angry"
    "named_emotion": r"\b(?:was|were|grew|became|looked)\s+(?:so\s+|very\s+|suddenly\s+)?(?:ashamed|terrified|angry|furious|sad|"
                     r"afraid|scared|embarrassed|nervous|guilty|jealous|happy|anxious|frightened|humiliated|relieved|horrified)\b",
    "it_seemed": r"\bit seemed\b",
    # words LLM prose overuses that the books use literally and rarely (about 2 per 100k words each)
    "rationed_ai_words": r"\b(?:linger(?:s|ed|ing)?|echo(?:es|ed|ing)?|tapestr(?:y|ies))\b",
}
# participial phrases: ", running…" trailing a clause, or a sentence opening on "Running…,"
PARTICIPLE_TRAIL = re.compile(r",\s+(?:\w+ly\s+)?(?!during|nothing|something|anything|everything|morning|evening|king|thing|"
                              r"string|ring|wing|bring|sing|sting|spring|swing|cling|sling|being)[a-z]{2,}ing\b")
PARTICIPLE_OPEN = re.compile(r"^(?!During|Nothing|Something|Anything|Everything|Morning|Evening|King|Thing|Being)[A-Z][a-z]+ing\b[^,.!?]{0,60},")
WEAK_END_WORDS = set("it of to up there then in on at for with by from him her them me us you that this the a an and but or as "
                     "out off down over".split())
SENSE_LEX = {
    "sound": set("""creak creaked creaking ring rang ringing hiss hissed thud thudded clatter clattered scream screamed whisper whispered
bell bells crack cracked snap snapped silence silent quiet loud gurgle squeal squealed rattle rattled groan groaned grunt grunted
thump bang banged echo echoed tick ticked roar roared shout shouted hum hummed drip dripped splash splashed crunch crunched scrape
scraped footsteps knock knocked rustle rustled wheeze wheezed murmur murmured""".split()),
    "smell": set("""smell smelled smelt stink stank stench reek reeked scent garlic smoke smoky perfume rot rotten rotting sour musk urine
sewage brimstone lye tallow vinegar""".split()),
    "touch_temperature": set("""cold warm hot wet damp rough smooth slick sticky heavy weight ice icy numb grip gripped chill chilled
cool soft slimy greasy gritty itch itched sting stung ache ached squeezed clammy scalding sodden""".split()),
    "taste": set("taste tasted tongue bitter salty sweet coppery bile".split()),
}


def senses_present(text: str) -> dict:
    ws = {w.lower() for w in words(text)}
    return {k: sorted(ws & lex) for k, lex in SENSE_LEX.items() if ws & lex}


def line_craft_stats(paragraphs: list[str]) -> dict:
    n_words = sum(len(words(p)) for p in paragraphs) or 1
    nar = " ".join(QUOTE_RE.sub(" ", p) for p in paragraphs)
    dlg = " ".join(" ".join(QUOTE_RE.findall(p)) for p in paragraphs)
    n_nar, n_dlg = max(1, len(words(nar))), max(1, len(words(dlg)))
    out = {}
    for k, pat in LC_PATTERNS.items():
        out[f"{k}_per_1k"] = per_k(len(re.findall(pat, norm("\n\n".join(paragraphs)), re.I)), n_words)
    out["weak_intensifiers_narration_per_1k"] = per_k(len(re.findall(LC_PATTERNS["weak_intensifiers"], norm(nar), re.I)), n_nar)
    out["weak_intensifiers_dialogue_per_1k"] = per_k(len(re.findall(LC_PATTERNS["weak_intensifiers"], norm(dlg), re.I)), n_dlg)
    ends = []
    for para in paragraphs:
        ss = split_sentences(para)
        if ss and words(ss[-1]):
            last = words(ss[-1])[-1].lower()
            ends.append(last in WEAK_END_WORDS or (last.endswith("ly") and len(last) > 4))
    out["weak_paragraph_endings_pct"] = pct(sum(ends), len(ends))
    out["nonvisual_senses_count"] = len(senses_present("\n\n".join(paragraphs)))
    sents = [s for p in paragraphs for s in split_sentences(norm(p))]
    out["participle_pileups_per_1k"] = per_k(sum(1 for s in sents if len(PARTICIPLE_TRAIL.findall(s)) >= 2), n_words)
    out["participle_openers_per_1k"] = per_k(sum(1 for s in sents if PARTICIPLE_OPEN.match(s.lstrip("“\"'*"))), n_words)
    return out


# --------------------------------------------------------------------------
# Core metric computation (shared with audit_draft.py)
# --------------------------------------------------------------------------
def compute_metrics(paragraphs: list[str], detail: bool = True) -> dict:
    sent_lens: list[int] = []
    sent_lens_nar: list[int] = []
    para_word_lens: list[int] = []
    para_sent_counts: list[int] = []
    all_words: list[str] = []
    nar_words: list[str] = []
    dlg_word_count = 0
    nar_word_count = 0
    punct = Counter()
    openers = Counter()
    tag_types = Counter()
    contractions_dlg = contractions_nar = 0
    italic_spans = 0
    italic_thought_paras = 0
    dialogue_paras = 0
    simile = 0
    narr_questions = 0
    exclaim = 0
    ellipses = 0
    total_sents = 0

    for para in paragraphs:
        pn = norm(para)
        pw = words(para)
        if not pw:
            continue
        para_word_lens.append(len(pw))
        sents = split_sentences(para)
        para_sent_counts.append(len(sents))
        all_words.extend(w.lower() for w in pw)

        dlg, nar = split_dialogue(para)
        dw, nw = words(dlg), words(nar)
        dlg_word_count += len(dw)
        nar_word_count += len(nw)
        nar_words.extend(w.lower() for w in nw)
        contractions_dlg += len(CONTRACTION_RE.findall(norm(dlg)))
        contractions_nar += len(CONTRACTION_RE.findall(norm(nar)))

        # punctuation
        punct["em_dash"] += para.count("—") + pn.count("--")
        punct["semicolon"] += para.count(";")
        punct["colon"] += len(re.findall(r":(?!\d)", para))
        punct["parenthetical"] += para.count("(")
        spans = re.findall(r"\*[^*]+\*", para)
        italic_spans += len(spans)
        if spans and not dlg and sum(len(words(s)) for s in spans) >= 0.6 * len(pw):
            italic_thought_paras += 1
        ellipses += pn.count("...") + pn.count("…")
        exclaim += para.count("!")
        simile += len(re.findall(r"\b(like a|like an|like the|like his|like her|like some|as if|as though)\b", pn, re.I))
        for s in split_sentences(nar):
            if s.strip().endswith("?"):
                narr_questions += 1

        # dialogue tag classification (one decision per dialogue paragraph)
        if dlg.strip():
            dialogue_paras += 1
            nar_low = [w.lower() for w in nw]
            if any(w in SPEECH_VERBS for w in nar_low):
                kind = "said_asked" if any(w in ("said", "asked", "says", "asks") for w in nar_low) else "other_speech_verb"
            elif len(nw) >= 2:
                kind = "action_beat"
            else:
                kind = "untagged"
            tag_types[kind] += 1

        for s in sents:
            sw = words(s)
            total_sents += 1
            sent_lens.append(len(sw))
            first = sw[0]
            openers[first] += 1
            stripped = s.lstrip("“\"'*( ")
            if not stripped.startswith(("“", '"')) and not s.lstrip().startswith(("“", '"')):
                sent_lens_nar.append(len(sw))

    n_words = len(all_words)
    n_sent = len(sent_lens) or 1
    frag = sum(1 for x in sent_lens if x <= 5)
    long_ = sum(1 for x in sent_lens if x >= 30)
    buckets = {"1-5": 0, "6-10": 0, "11-15": 0, "16-20": 0, "21-29": 0, "30-39": 0, "40+": 0}
    for x in sent_lens:
        k = ("1-5" if x <= 5 else "6-10" if x <= 10 else "11-15" if x <= 15 else "16-20" if x <= 20
             else "21-29" if x <= 29 else "30-39" if x <= 39 else "40+")
        buckets[k] += 1
    pbuckets = {"1 sentence": 0, "2-3 sentences": 0, "4-6 sentences": 0, "7+ sentences": 0}
    for c in para_sent_counts:
        k = "1 sentence" if c <= 1 else "2-3 sentences" if c <= 3 else "4-6 sentences" if c <= 6 else "7+ sentences"
        pbuckets[k] += 1
    n_para = len(para_word_lens) or 1

    # consecutive sentence-length variation (rhythm)
    deltas = [abs(a - b) for a, b in zip(sent_lens, sent_lens[1:])]

    conj = {w: openers[w] for w in ("And", "But", "So", "Or", "Yet", "Then")}
    ly = [w for w in all_words if w.endswith("ly") and len(w) > 4 and w not in LY_NOT_ADVERBS]
    filt = Counter(w for w in all_words if w in FILTER_WORDS)
    filt_core_n = sum(filt[w] for w in FILTER_CORE)
    filt_nar = Counter(w for w in nar_words if w in FILTER_WORDS)

    # TTR: raw + standardised (mean TTR over 1,000-word windows; comparable across lengths)
    windows = [all_words[i:i + 1000] for i in range(0, len(all_words) - 999, 1000)]
    sttr = round(st.mean(len(set(w)) / 1000 for w in windows), 4) if windows else (
        round(len(set(all_words)) / max(1, n_words), 4))

    pronoun_open = sum(openers[w] for w in ("He", "She", "They", "I", "It"))
    m = {
        "words": n_words,
        "sentences": len(sent_lens),
        "paragraphs": len(para_word_lens),
        "sentence_length": dist_summary(sent_lens),
        "narration_sentence_length": dist_summary(sent_lens_nar),
        "burstiness_cv": round(st.pstdev(sent_lens) / st.mean(sent_lens), 3) if sent_lens else 0,
        "mean_adjacent_length_delta": round(st.mean(deltas), 2) if deltas else 0,
        "pct_fragments_1_5": pct(frag, n_sent),
        "pct_long_30_plus": pct(long_, n_sent),
        "sentence_length_buckets_pct": {k: pct(v, n_sent) for k, v in buckets.items()},
        "paragraph_words": dist_summary(para_word_lens),
        "paragraph_sentences_buckets_pct": {k: pct(v, n_para) for k, v in pbuckets.items()},
        "pct_one_sentence_paragraphs": pct(pbuckets["1 sentence"], n_para),
        "punctuation_per_1k_words": {k: per_k(v, n_words) for k, v in punct.items()},
        "italic_spans_per_1k_words": per_k(italic_spans, n_words),
        "italic_thought_paragraphs_pct": pct(italic_thought_paras, n_para),
        "ellipses_per_1k_words": per_k(ellipses, n_words),
        "exclamations_per_1k_words": per_k(exclaim, n_words),
        "similes_per_1k_words": per_k(simile, n_words),
        "narration_questions_per_1k_words": per_k(narr_questions, n_words),
        "conjunction_openers_pct_of_sentences": {k: pct(v, n_sent) for k, v in conj.items()},
        "conjunction_openers_total_pct": pct(sum(conj.values()), n_sent),
        "pronoun_openers_pct": pct(pronoun_open, n_sent),
        "ttr_raw": round(len(set(all_words)) / max(1, n_words), 4),
        "sttr_1000": sttr,
        "adverb_ly_per_1k_words": per_k(len(ly), n_words),
        "filter_words_per_1k_words": per_k(sum(filt.values()), n_words),
        "filter_core_per_1k_words": per_k(filt_core_n, n_words),
        "filter_core_per_500_words": round(per_k(filt_core_n, n_words) / 2, 2),
        "filter_word_counts_per_1k": {w: per_k(filt[w], n_words) for w in FILTER_WORDS},
        "filter_words_in_narration_per_1k_narr_words": per_k(sum(filt_nar.values()), nar_word_count),
        "dialogue_word_pct": pct(dlg_word_count, dlg_word_count + nar_word_count),
        "dialogue_paragraph_pct": pct(dialogue_paras, n_para),
        "dialogue_tag_distribution_pct": {k: pct(tag_types[k], dialogue_paras)
                                          for k in ("said_asked", "other_speech_verb", "action_beat", "untagged")},
        "contractions_per_1k_dialogue_words": per_k(contractions_dlg, dlg_word_count),
        "contractions_per_1k_narration_words": per_k(contractions_nar, nar_word_count),
    }
    m.update(dialogue_line_stats(paragraphs))
    m.update(device_stats(paragraphs))
    m.update(line_craft_stats(paragraphs))
    if detail:
        verbs = Counter()
        sens = Counter()
        content = Counter()
        for w in nar_words:
            if w in STOPWORDS:
                continue
            content[w] += 1
            if w in IRREGULAR_PAST or (w.endswith("ed") and len(w) > 4 and w not in ED_NOT_VERBS):
                verbs[w] += 1
            if w in SENSORY_LOOKUP:
                sens[w] += 1
        sense_tot = Counter()
        for w, c in sens.items():
            sense_tot[SENSORY_LOOKUP[w]] += c
        st_total = sum(sense_tot.values()) or 1
        m["top_50_verbs_narration"] = verbs.most_common(50)
        m["top_50_sensory_adjectives"] = sens.most_common(50)
        m["sensory_domain_share_pct"] = {k: pct(v, st_total) for k, v in sense_tot.most_common()}
        m["top_40_content_words"] = content.most_common(40)
        m["top_25_sentence_openers"] = openers.most_common(25)
        m["top_30_ly_adverbs"] = Counter(ly).most_common(30)
        m["speech_verbs_used"] = Counter(
            w for p in paragraphs for w in (x.lower() for x in words(split_dialogue(p)[1])) if w in SPEECH_VERBS
        ).most_common(20)
    return m


def chapter_bands(chapters: list[tuple[str, list[str]]]) -> dict:
    """Per-chapter distributions of the metrics the audit scores, for tolerance bands."""
    keys = ["sentence_length.mean", "sentence_length.stdev", "burstiness_cv", "pct_fragments_1_5", "pct_long_30_plus",
            "adverb_ly_per_1k_words", "filter_core_per_1k_words", "filter_words_per_1k_words", "dialogue_word_pct",
            "pct_one_sentence_paragraphs", "paragraph_words.mean", "punctuation_per_1k_words.em_dash",
            "punctuation_per_1k_words.semicolon", "conjunction_openers_total_pct", "sttr_1000",
            "contractions_per_1k_dialogue_words", "similes_per_1k_words", "exclamations_per_1k_words",
            "dialogue_tag_distribution_pct.said_asked", "dialogue_tag_distribution_pct.action_beat",
            "dialogue_tag_distribution_pct.untagged", "italic_spans_per_1k_words", "mean_adjacent_length_delta",
            "dialogue_line_words.mean", "dialogue_line_words.median", "pct_dialogue_lines_le5_words",
            "pct_dialogue_lines_ge15_words", "dialogue_lines_question_pct", "short_volley_runs_per_10k_words",
            "comeback_toppers_per_10k_words"] + [f"devices_per_10k_words.{k}" for k in DEVICES] + [
                "weak_intensifiers_narration_per_1k", "weak_intensifiers_dialogue_per_1k", "redundant_modifiers_per_1k",
                "filter_constructions_per_1k", "felt_plus_emotion_per_1k", "of_chains_per_1k", "generic_verbs_per_1k",
                "weak_paragraph_endings_pct", "nonvisual_senses_count", "named_emotion_per_1k", "it_seemed_per_1k",
                "rationed_ai_words_per_1k", "participle_pileups_per_1k", "participle_openers_per_1k"]
    vals = {k: [] for k in keys}
    for _, paras in chapters:
        if sum(len(words(p)) for p in paras) < 800:
            continue
        m = compute_metrics(paras, detail=False)
        for k in keys:
            v = m
            for part in k.split("."):
                v = v.get(part, 0) if isinstance(v, dict) else 0
            vals[k].append(v)
    return {k: dist_summary(v) for k, v in vals.items()}


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------
def md_report(report: dict) -> str:
    c = report["corpus"]
    L = []
    a = L.append
    a("# 01 — Stylometric Baseline\n")
    a(f"Generated {report['generated']} by `analyze_metrics.py`. Sources: " +
      ", ".join(f"*{s['title']}* ({s['chapters']} chapters, {s['words']:,} words)" for s in report["sources"]) + ".\n")
    a("All counts are measured, not estimated. Method notes are at the end. The `chapter_bands` block in the JSON "
      "(p10–p90 across chapters) is what `audit_draft.py` scores against.\n")
    a("## 1. Sentence & paragraph architecture\n")
    sl = c["sentence_length"]
    a("| Metric | Combined | " + " | ".join(b["title"] for b in report["per_book"]) + " |")
    a("|---|---|" + "---|" * len(report["per_book"]))

    def row(label, getter):
        a(f"| {label} | {getter(c)} | " + " | ".join(str(getter(b['metrics'])) for b in report["per_book"]) + " |")
    row("Words", lambda m: f"{m['words']:,}")
    row("Sentences", lambda m: f"{m['sentences']:,}")
    row("Mean sentence length (words)", lambda m: m["sentence_length"]["mean"])
    row("Median sentence length", lambda m: m["sentence_length"]["median"])
    row("Std. dev. (burstiness)", lambda m: m["sentence_length"]["stdev"])
    row("Coefficient of variation", lambda m: m["burstiness_cv"])
    row("Mean jump between adjacent sentences", lambda m: m["mean_adjacent_length_delta"])
    row("% fragments (1–5 words)", lambda m: m["pct_fragments_1_5"])
    row("% long (30+ words)", lambda m: m["pct_long_30_plus"])
    row("Narration-only mean sentence length", lambda m: m["narration_sentence_length"]["mean"])
    row("Mean paragraph length (words)", lambda m: m["paragraph_words"]["mean"])
    row("Median paragraph length", lambda m: m["paragraph_words"]["median"])
    row("% one-sentence paragraphs", lambda m: m["pct_one_sentence_paragraphs"])
    a("")
    a("**Sentence length distribution (% of sentences):** " +
      ", ".join(f"{k}: {v}%" for k, v in c["sentence_length_buckets_pct"].items()))
    a("")
    a("**Paragraph size distribution (% of paragraphs):** " +
      ", ".join(f"{k}: {v}%" for k, v in c["paragraph_sentences_buckets_pct"].items()))
    a(f"\nSentence-length p10/p25/p75/p90: {sl['p10']} / {sl['p25']} / {sl['p75']} / {sl['p90']}; longest: {sl['max']}.\n")

    a("## 2. Syntactic habits (per 1,000 words unless marked)\n")
    a("| Habit | Combined | " + " | ".join(b["title"] for b in report["per_book"]) + " |")
    a("|---|---|" + "---|" * len(report["per_book"]))
    row("Em-dashes", lambda m: m["punctuation_per_1k_words"]["em_dash"])
    row("Semicolons", lambda m: m["punctuation_per_1k_words"]["semicolon"])
    row("Colons", lambda m: m["punctuation_per_1k_words"]["colon"])
    row("Parentheticals", lambda m: m["punctuation_per_1k_words"]["parenthetical"])
    row("Italic spans", lambda m: m["italic_spans_per_1k_words"])
    row("% paragraphs that are italic thought", lambda m: m["italic_thought_paragraphs_pct"])
    row("Ellipses", lambda m: m["ellipses_per_1k_words"])
    row("Exclamation marks", lambda m: m["exclamations_per_1k_words"])
    row("Similes (like a / as if / as though)", lambda m: m["similes_per_1k_words"])
    row("Questions in narration", lambda m: m["narration_questions_per_1k_words"])
    row("% sentences opening with And/But/So/Or/Yet/Then", lambda m: m["conjunction_openers_total_pct"])
    row("% sentences opening with a pronoun", lambda m: m["pronoun_openers_pct"])
    a("")
    a("Conjunction openers (% of all sentences): " +
      ", ".join(f"{k} {v}%" for k, v in c["conjunction_openers_pct_of_sentences"].items()))
    a("\nTop sentence openers: " + ", ".join(f"{w} ({n})" for w, n in c["top_25_sentence_openers"]) + "\n")

    a("## 3. Lexical profile\n")
    a(f"- Type-token ratio (raw, whole corpus): **{c['ttr_raw']}** (falls with length; not comparable to a chapter).")
    a(f"- Standardised TTR (mean over 1,000-word windows): **{c['sttr_1000']}** — use this one for drafts.")
    a(f"- `-ly` adverbs: **{c['adverb_ly_per_1k_words']} per 1,000 words**.")
    a(f"- Filter words (full list): **{c['filter_words_per_1k_words']} per 1,000**; core seven "
      f"(felt/saw/heard/noticed/wondered/seemed/realized): **{c['filter_core_per_1k_words']} per 1,000** "
      f"= **{c['filter_core_per_500_words']} per 500**.")
    a("\nFilter-word breakdown (per 1,000 words): " +
      ", ".join(f"{w} {v}" for w, v in c["filter_word_counts_per_1k"].items() if v) + "\n")
    a("**Top 50 narration verbs (past-tense forms):** " + ", ".join(f"{w} ({n})" for w, n in c["top_50_verbs_narration"]) + "\n")
    a("**Top 50 sensory adjectives:** " + ", ".join(f"{w} ({n})" for w, n in c["top_50_sensory_adjectives"]) + "\n")
    a("**Sensory domain share (of sensory-adjective hits):** " +
      ", ".join(f"{k} {v}%" for k, v in c["sensory_domain_share_pct"].items()) + "\n")
    a("**Top 30 `-ly` adverbs:** " + ", ".join(f"{w} ({n})" for w, n in c["top_30_ly_adverbs"]) + "\n")
    a("**Top content words (narration):** " + ", ".join(f"{w} ({n})" for w, n in c["top_40_content_words"]) + "\n")

    a("## 4. Dialogue mechanics\n")
    a(f"- Dialogue share of all words: **{c['dialogue_word_pct']}%** (narration {round(100 - c['dialogue_word_pct'], 2)}%).")
    a(f"- Paragraphs containing dialogue: **{c['dialogue_paragraph_pct']}%**.")
    d = c["dialogue_tag_distribution_pct"]
    a(f"- Dialogue paragraph attribution: said/asked **{d['said_asked']}%**, other speech verb **{d['other_speech_verb']}%**, "
      f"action beat only **{d['action_beat']}%**, untagged **{d['untagged']}%**.")
    a(f"- Contractions: **{c['contractions_per_1k_dialogue_words']} per 1,000 dialogue words**, "
      f"**{c['contractions_per_1k_narration_words']} per 1,000 narration words** (narration contracts too — close third).")
    dl = c["dialogue_line_words"]
    a(f"- **Spoken line length** (words of speech per dialogue paragraph): mean **{dl['mean']}**, median **{dl['median']}**, "
      f"p25 {dl['p25']}, p75 {dl['p75']}, p90 {dl['p90']}.")
    a(f"- Spoken lines of 5 words or fewer: **{c['pct_dialogue_lines_le5_words']}%**; 15+ words: **{c['pct_dialogue_lines_ge15_words']}%**; "
      f"lines containing a question: **{c['dialogue_lines_question_pct']}%**.")
    a(f"- Short-volley runs (4+ consecutive dialogue paragraphs of ≤5 spoken words): **{c['short_volley_runs_per_10k_words']} per 10k words**.")
    a(f"- Comeback toppers (two consecutive ≤6-word lines sharing a content word, e.g. \"They do that.\" / \"I know they do that.\"): "
      f"**{c['comeback_toppers_per_10k_words']} per 10k words**.")
    a("- Speech verbs actually used: " + ", ".join(f"{w} ({n})" for w, n in c["speech_verbs_used"]) + "\n")

    a("## 5. Chapter-level tolerance bands (used by the audit)\n")
    a("| Metric | p10 | median | p90 |")
    a("|---|---|---|---|")
    for k, v in report["chapter_bands"].items():
        if v:
            a(f"| {k} | {v['p10']} | {v['median']} | {v['p90']} |")
    a("\n## 6. Device ledger (signature moves per 10k words, whole corpus)\n")
    a("These are the voice's recognisable moves. Each is fine in its place; a draft that uses any of them far above the "
      "books' rate reads as a template. The audit flags anything above the chapter p90.\n")
    a("| Device | per 10k words |")
    a("|---|---|")
    for k, v in c["devices_per_10k_words"].items():
        a(f"| {k} | {v} |")
    a("\n## 7. Line craft (specificity, distance, modifiers, endings, senses)\n")
    a("| Measure | Whole corpus |")
    a("|---|---|")
    for k in ["weak_intensifiers_narration_per_1k", "weak_intensifiers_dialogue_per_1k", "redundant_modifiers_per_1k",
              "filter_constructions_per_1k", "felt_plus_emotion_per_1k", "of_chains_per_1k", "generic_verbs_per_1k",
              "weak_paragraph_endings_pct", "named_emotion_per_1k", "it_seemed_per_1k", "rationed_ai_words_per_1k",
              "participle_pileups_per_1k", "participle_openers_per_1k"]:
        a(f"| {k} | {c[k]} |")
    a("\nWeak intensifiers = very/really/just/slightly/suddenly/quite/somewhat/rather/totally/utterly/truly/extremely/incredibly. "
      "Weak paragraph ending = last word is a function word (it, of, to, up, there, them…) or an -ly adverb. "
      "Every source chapter uses at least two non-visual senses (sound, smell, touch/temperature, taste).")
    a("\n## Method notes\n")
    a("- Text comes from the EPUB spine (chapters, prologue, epilogue only; front matter, maps, teaser excluded). "
      "`<em>` is kept as `*italics*`.")
    a("- Sentences split on terminal punctuation followed by a capital or opening quote; abbreviations and ellipses protected. "
      "Dialogue sentences count as sentences, so fragments include short spoken lines.")
    a("- Dialogue = text inside quotation marks. A dialogue paragraph is *said/asked* if its narration contains said/asked, "
      "*other speech verb* if it contains another speech verb, *action beat* if it has 2+ narration words and no speech verb, "
      "*untagged* otherwise.")
    a("- Verbs and sensory adjectives use stdlib heuristics (past-tense morphology + irregular list; curated sensory lexicon). "
      "Treat their rankings as reliable and their absolute counts as approximate.")
    a("- `-ly` adverbs exclude a list of common -ly non-adverbs (family, only, friendly, ugly…).")
    return "\n".join(L) + "\n"


def default_inputs() -> list[str]:
    root = HERE.parent
    man = root / "manuscripts"
    if man.is_dir() and textio.discover([str(man)]):
        return [str(man)]
    return [str(p) for p in sorted(root.glob("*.epub")) if re.search(r"Way of Shadows|Shadow's Edge", p.name)]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="*")
    ap.add_argument("--out", default=str(HERE))
    args = ap.parse_args()
    files = textio.discover(args.inputs or default_inputs())
    if not files:
        sys.exit("No .txt/.md/.epub input found.")
    stamp = lambda: datetime.now().strftime("%H:%M:%S")  # noqa: E731
    all_chapters, sources, per_book = [], [], []
    for f in files:
        chs = textio.load(f)
        paras = [p for _, ps in chs for p in ps]
        title = re.sub(r"\s*-\s*Brent Weeks$", "", f.stem)
        print(f"[{stamp()}] measuring {title}: {len(chs)} chapters")
        m = compute_metrics(paras, detail=False)
        sources.append({"file": f.name, "title": title, "chapters": len(chs), "words": m["words"]})
        per_book.append({"title": title, "metrics": m})
        all_chapters.extend(chs)
    corpus = compute_metrics([p for _, ps in all_chapters for p in ps], detail=True)
    report = {"generated": datetime.now().isoformat(timespec="seconds"), "sources": sources, "corpus": corpus,
              "per_book": per_book, "chapter_bands": chapter_bands(all_chapters)}
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "01_stylometric_baseline.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (out / "01_stylometric_baseline.md").write_text(md_report(report))
    print(f"[{stamp()}] wrote {out / '01_stylometric_baseline.json'} and .md")


if __name__ == "__main__":
    main()
