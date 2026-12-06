#!/usr/bin/env python3
"""Pull the full verbatim exemplar passages from your own copies of the books.

03_exemplar_bank.md holds anchors (chapter + first words + last words), short
key-line quotes and annotations. This script resolves those anchors against
your local EPUBs and writes the full passages to
prose_engine/exemplars_full.local.md, which is git-ignored so the published
novels' text never lands in the repository.

Usage:
    python3 prose_engine/extract_exemplars.py            # write the local file
    python3 prose_engine/extract_exemplars.py --check    # only verify anchors + word counts
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import textio  # noqa: E402

BOOKS = {"WOS": "The Way of Shadows", "SE": "Shadow's Edge"}

# (id, mode, book, chapter, start anchor, end anchor)  -- anchors are verbatim, curly quotes as in the EPUB
EXEMPLARS = [
    ("A1", "A", "WOS", "chap-1", "Above him, the assassin reached two fingers", "it didn’t take much imagination to guess."),
    ("A2", "A", "WOS", "chap-15", "He swept Azoth off the ground as if he were a kitten", "seemed further and further away."),
    ("A3", "A", "WOS", "chap-24", "He recovered late, and it was as if his training abandoned him.", "He’d done it just like Durzo had taught."),
    ("A4", "A", "SE", "chap-27", "Kylar caught one of the mugger’s flailing hands", "They hurried to Death’s embrace."),
    ("A5", "A", "WOS", "chap-59", "Durzo caught the bow in his hand", "He was already gone."),
    ("A6", "A", "WOS", "chap-7", "“I don’t want to spar at all", "He didn’t offer to help Lord Gyre stand."),
    ("B1", "B", "WOS", "chap-11", "“He really does have you nervous", "“I don’t think he has it in him.”"),
    ("B2", "B", "WOS", "chap-11", "“You see more than most, don’t you,” Momma K said.", "“First kill, too,” Momma K said. “Good.”"),
    ("B3", "B", "WOS", "chap-2", "Azoth held out his four coppers.", "Go bugger yourself, Ratty Fatty.”"),
    ("B4", "B", "SE", "chap-5", "He beckoned her forward, and she climbed", "“You’re already a whore.”"),
    ("B5", "B", "WOS", "chap-60", "He threw a garlic clove in his mouth.", "he’d never let himself see the evil there."),
    ("B6", "B", "WOS", "chap-7", "“The duke?” the guard asked.", "he decided he liked him."),
    ("B7", "B", "WOS", "chap-7", "Logan removed his helmet, and he was red-faced", "“Yes, sir!”"),
    ("C1", "C", "SE", "chap-3", "Hell’s Asshole was no place for a king.", "that sanity-breaking sound."),
    ("C2", "C", "WOS", "chap-2", "They were propped against a wall several blocks away", "Jarl didn’t even notice."),
    ("C3", "C", "WOS", "chap-15", "Rat’s sadism was evident.", "Rat’s death had been even more horrible."),
    ("C4", "C", "SE", "chap-16", "Jarl hadn’t banged since he’d become Shinga.", "they never tried."),
    ("C5", "C", "WOS", "chap-2", "Looking at that treasure, part of Azoth", "He knew who he’d kill first."),
    ("C6", "C", "WOS", "chap-7", "Solon Tofusin led the nag", "The squalor there made the wealth here obscene."),
    ("D1", "D", "WOS", "chap-24", "Kylar was awake instantly.", "The third time, he didn’t."),
    ("D2", "D", "SE", "chap-16", "So Kylar materialized in front of the Shinga.", "but the effect was worth it."),
    ("D3", "D", "SE", "chap-5", "If the guard was like most men", "“I, uh, don’t think that would be a problem,” he said."),
    ("D4", "D", "WOS", "chap-15", "Azoth’s training was brutally hard", "Azoth’s life was good."),
    ("D5", "D", "SE", "chap-71", "Something splashed on his cheek.", "But he would never forgive her."),
    ("D6", "D", "WOS", "chap-59", "Durzo’s heart had just leapt out that goddam window.", "*Where did I go wrong?*"),
]


def find_epub(title: str, roots: list[Path]) -> Path | None:
    for root in roots:
        for p in root.glob("*.epub"):
            if title.lower() in p.name.lower():
                return p
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="verify anchors and print word counts only")
    ap.add_argument("--books-dir", action="append", default=[], help="folder holding the EPUBs (repeatable)")
    args = ap.parse_args()
    roots = [Path(d) for d in args.books_dir] + [HERE.parent / "manuscripts", HERE.parent]
    chapters = {}
    for key, title in BOOKS.items():
        path = find_epub(title, roots)
        if not path:
            sys.exit(f"Could not find an EPUB for {title!r}; pass --books-dir.")
        chapters[key] = {cid: "\n\n".join(ps) for cid, ps in textio.load(path)}

    out, failures = ["# Exemplar passages (local only — do not commit)\n"], 0
    for ex_id, mode, book, chap, start, end in EXEMPLARS:
        text = chapters[book].get(chap, "")
        i = text.find(start)
        j = text.find(end, i + 1) if i >= 0 else -1
        if i < 0 or j < 0:
            failures += 1
            print(f"{ex_id}: ANCHOR NOT FOUND ({book} {chap})")
            continue
        passage = text[i:j + len(end)]
        n = len(re.findall(r"\S+", passage))
        print(f"{ex_id} [{mode}] {book} {chap}: {n} words")
        out.append(f"## {ex_id} — Mode {mode} — *{BOOKS[book]}*, {chap}\n\n{passage}\n")
    if failures:
        sys.exit(f"{failures} anchor(s) failed")
    if not args.check:
        dest = HERE / "exemplars_full.local.md"
        dest.write_text("\n".join(out))
        print(f"wrote {dest}")


if __name__ == "__main__":
    main()
