#!/usr/bin/env python3
"""Structural checks for the retrospective register (see REGISTER_RETROSPECTIVE.md).

The Night Angel baseline punishes this register: long cumulative sentences,
one block paragraph, connective-led sentences and a narrator who interprets.
The reference passage scores 61.6 on the baseline audit even though it is
exactly what we want. So passages in this register are checked here instead.

These are NOT statistical bands. They come from one reference passage of
about 300 words, so they test shape (does the passage do the moves?) rather
than matching numbers. Each check is pass/fail with a weight; the register
score blends the weighted pass rate 75/25 with the same phrase-cleanliness
score the main audit uses.

Used by:  python3 prose_engine/audit_draft.py DRAFT.md --register retrospective
"""
from __future__ import annotations

import re

from analyze_metrics import WEAK_END_WORDS, senses_present, split_sentences, words

# Sentence-initial logical connectives: the "argument" spine of the register.
CONNECTIVES = re.compile(
    r"^(?:so|but|yet|still|and so|even as|even when|even though|as|because|which was why|which is why|"
    r"until|though|although|since|when|once|only|after all|then again)\b", re.I)
# Abstract-noun suffixes (rough proxy for conceptual vocabulary).
ABSTRACT = re.compile(r"\b[a-z]{3,}(?:tion|sion|ity|ness|ment|ance|ence|ism|ship|hood)s?\b", re.I)
STOP = set("""the a an and or but so of to in on at by for with from as into onto over under that this these those
he she they it i we you me him her them us my his their our your its was were is are be been had has have
would could should will did do does not no there then than when while what which who whom whose where
some all any each every one two very just more most such own same also even only about""".split())

# (key, label, weight, advice when failing)
CHECKS = [
    ("concrete_first", "Concrete before abstract: abstraction density rises after the opening third", 3,
     "open on hard particulars (objects, brands, places, trade words); save the big abstract nouns for after "
     "the reader is holding something"),
    ("ring", "Ring: the opening image returns in the last two sentences", 3,
     "bring the opening object or gesture back at the end, so the passage can say what it meant"),
    ("cascade", "At least one cumulative cascade (40+ words)", 2,
     "build one long sentence by renaming: base clause, then appositives that sharpen, closing on a physical action"),
    ("cascade_cap", "Cascades rationed (no more than one 40+ sentence per 120 words)", 2,
     "too many cascades in a row read as breathless; let a 15–25 word plain sentence sit between them"),
    ("long_share", "Long-sentence share 30–70% (sentences of 25+ words)", 2,
     "this register thinks in long sentences; if under 30%, join the summary beats; if over 70%, give the "
     "montage plain mid-length sentences"),
    ("no_breathless_run", "No three 35+ word sentences in a row", 1,
     "split the middle one or make it a plain montage sentence"),
    ("spine", "Connective spine: 15–60% of sentences open on So/But/Even as/Still/Which was why…", 2,
     "make the paragraph an argument: each sentence should follow from, push against, or concede the last"),
    ("opener_variety", "Openers varied (no first word on more than 25% of sentences)", 1,
     "vary the entry point: time phrase, subordinate clause, subject, existential 'There was', fragment"),
    ("particulars", "Named particulars: 2+ proper nouns, brands or numbers per 300 words", 2,
     "name the store, the town, the drink, the brand, the count. Named things make memory credible"),
    ("landing", "Lands on a stressed content word", 2,
     "end the last sentence on its heaviest word (a noun or verb with weight), not on a pronoun or preposition"),
    ("senses", "Two or more non-visual senses", 1,
     "memory lives in sound, smell, weight and taste; anchor at least two"),
]


def _content_words(s: str) -> set[str]:
    return {w.lower() for w in words(s) if len(w) > 3 and w.lower() not in STOP}


def _stem(w: str) -> str:
    return re.sub(r"(?:ing|ed|es|s)$", "", w)


def check(text: str) -> dict:
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    paras = [p for p in paras if not re.fullmatch(r"(?:-{3,}|\*{3,}|(?:\* ){2,}\*|#+.*)", p)]
    sents = [s for p in paras for s in split_sentences(p)]
    lens = [len(words(s)) for s in sents]
    n = len(sents) or 1
    total = sum(lens) or 1
    res: dict[str, tuple[bool, str]] = {}

    third = max(1, n // 3)
    first_txt, rest_txt = " ".join(sents[:third]), " ".join(sents[third:])
    d_first = len(ABSTRACT.findall(first_txt)) / max(1, len(words(first_txt)))
    d_rest = len(ABSTRACT.findall(rest_txt)) / max(1, len(words(rest_txt)))
    res["concrete_first"] = (d_rest >= d_first,
                             f"abstract nouns per 100 words: opening {100 * d_first:.1f}, rest {100 * d_rest:.1f}")

    opening = {_stem(w) for w in _content_words(sents[0])} if sents else set()
    closing = {_stem(w) for w in _content_words(" ".join(sents[-2:]))} if len(sents) > 2 else set()
    shared = sorted(opening & closing)
    res["ring"] = (bool(shared), f"shared: {', '.join(shared[:5]) or 'none'}")

    n_casc = sum(1 for x in lens if x >= 40)
    res["cascade"] = (n_casc >= 1, f"{n_casc} sentence(s) of 40+ words")
    res["cascade_cap"] = (n_casc <= max(1, total // 120), f"{n_casc} cascades in {total} words")

    long_share = 100 * sum(1 for x in lens if x >= 25) / n
    res["long_share"] = (30 <= long_share <= 70, f"{long_share:.0f}% of sentences are 25+ words")

    run = max((k for k in range(1, 4) for i in range(len(lens) - k + 1)
               if all(x >= 35 for x in lens[i:i + k])), default=0)
    res["no_breathless_run"] = (run < 3, f"longest run of 35+ word sentences: {run}")

    spine = 100 * sum(1 for s in sents if CONNECTIVES.match(s.strip("“”\"' "))) / n
    res["spine"] = (15 <= spine <= 60, f"{spine:.0f}% of sentences open on a connective")

    firsts = [words(s)[0].lower() for s in sents if words(s)]
    top = max((firsts.count(f) for f in set(firsts)), default=0)
    res["opener_variety"] = (top / n <= 0.25 or n < 4,
                             f"most common opener used {top}× in {n} sentences")

    named = 0
    for s in sents:
        toks = s.split()
        named += sum(1 for t in toks[1:] if re.match(r"[A-Z][a-z]", t.strip("“”\"'(,.;:—")) and t.strip("“”\"'(,.;:—") != "I")
    named += len(re.findall(r"\b(?:\d+|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleven|twelve|"
                             r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty)\b",
                             text, re.I))
    per300 = 300 * named / total
    res["particulars"] = (per300 >= 2, f"{named} named particulars ({per300:.1f} per 300 words)")

    last_words = words(sents[-1]) if sents else []
    last = last_words[-1].lower() if last_words else ""
    res["landing"] = (bool(last) and last not in WEAK_END_WORDS and not (last.endswith("ly") and len(last) > 4),
                      f"last word: “{last}”")

    found = senses_present(text)
    res["senses"] = (len(found) >= 2, ", ".join(f"{k}: {'/'.join(v[:3])}" for k, v in found.items()) or "none found "
                     "(lexicon is rough: confirm by reading)")

    rows, got, tot = [], 0.0, 0.0
    for key, label, weight, advice in CHECKS:
        ok, detail = res[key]
        rows.append({"check": key, "label": label, "pass": ok, "detail": detail, "advice": "" if ok else advice,
                     "weight": weight})
        tot += weight
        got += weight if ok else 0
    return {"register": "retrospective", "sentences": n, "words": total, "mean_sentence": round(total / n, 1),
            "checks": rows, "structure_score": round(100 * got / tot, 1)}
