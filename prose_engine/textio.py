"""Shared text loading for the prose engine (stdlib only).

Reads .txt, .md and .epub files. EPUBs are read in spine order; only
chapter/prologue/epilogue documents are kept; <em>/<i> become *italics*;
each <p> becomes one paragraph separated by a blank line.
"""
from __future__ import annotations

import html
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

BODY_DOC = re.compile(r"(chap|prol|epil|part)[-_]?\d*", re.I)


def _xhtml_to_paragraphs(raw: str) -> list[str]:
    raw = re.sub(r"<(head)[^>]*>.*?</\1>", "", raw, flags=re.S | re.I)
    raw = re.sub(r"<span class=\"dropcap\">(.*?)</span>", r"\1", raw, flags=re.S)
    paras = []
    for m in re.finditer(r"<(p|h1|h2|h3)\b([^>]*)>(.*?)</\1>", raw, flags=re.S | re.I):
        tag, attrs, inner = m.group(1).lower(), m.group(2), m.group(3)
        if tag != "p" or re.search(r'class="(cn|img|ct|pn|pt)"', attrs):
            continue
        inner = re.sub(r"<a\b[^>]*>(\d+)</a>", "", inner)
        inner = re.sub(r"</?(em|i)\b[^>]*>", "*", inner, flags=re.I)
        inner = re.sub(r"<br\s*/?>", " ", inner)
        inner = re.sub(r"<[^>]+>", "", inner)
        text = html.unescape(inner)
        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"\*\s*\*", "", text)          # empty italics from drop caps
        text = re.sub(r"^\*([A-Z])\*\s?", r"\1", text)  # italic drop-cap letter
        text = re.sub(r"^([A-Z]) (?=[a-z])", r"\1", text)  # "A zoth" -> "Azoth"
        if text and not re.fullmatch(r"[\W\d]+", text):
            paras.append(text)
    return paras


def read_epub(path: Path) -> list[tuple[str, list[str]]]:
    """Return [(chapter_id, [paragraphs])] in reading order."""
    z = zipfile.ZipFile(path)
    container = ET.fromstring(z.read("META-INF/container.xml"))
    opf_path = next(e.attrib["full-path"] for e in container.iter() if e.tag.endswith("rootfile"))
    base = opf_path.rsplit("/", 1)[0] + "/" if "/" in opf_path else ""
    opf = ET.fromstring(z.read(opf_path))
    manifest = {e.attrib["id"]: e.attrib["href"] for e in opf.iter() if e.tag.endswith("item")}
    spine = [e.attrib["idref"] for e in opf.iter() if e.tag.endswith("itemref")]
    out = []
    for idref in spine:
        href = manifest.get(idref, "")
        name = Path(href).stem
        if not BODY_DOC.search(name):
            continue
        raw = z.read(base + href).decode("utf-8", "replace")
        paras = _xhtml_to_paragraphs(raw)
        if paras:
            m = re.search(r"(chap|prol|epil|part)[-_]?(\d*)", name, re.I)
            out.append((f"{m.group(1).lower()}-{m.group(2) or '1'}", paras))
    return out


def read_plain(path: Path) -> list[tuple[str, list[str]]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = text.replace("\r\n", "\n")
    # split chapters on markdown headings or "Chapter N" lines
    parts = re.split(r"\n(?=#{1,3} |chapter \w+\s*\n)", text, flags=re.I)
    out = []
    for i, part in enumerate(parts, 1):
        lines = part.strip().split("\n")
        label = f"part-{i}"
        if lines and (lines[0].startswith("#") or lines[0].lower().startswith("chapter")):
            label = lines[0].lstrip("# ").strip()[:40] or label
            lines = lines[1:]
        paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", "\n".join(lines))]
        paras = [p for p in paras if p and not re.fullmatch(r"[\W\d]+", p)]
        if paras:
            out.append((label, paras))
    return out


def load(path: str | Path) -> list[tuple[str, list[str]]]:
    path = Path(path)
    if path.suffix.lower() == ".epub":
        return read_epub(path)
    return read_plain(path)


def discover(inputs: list[str]) -> list[Path]:
    files: list[Path] = []
    for item in inputs:
        p = Path(item)
        if p.is_dir():
            for ext in ("*.txt", "*.md", "*.epub"):
                files.extend(sorted(p.glob(ext)))
        elif p.exists():
            files.append(p)
    return files
