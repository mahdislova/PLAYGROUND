"""Build a finished EPUB 3 of All Who Enter (The New Communion, Book One) from the manuscript folder.

Usage: python3 tools/make_epub.py
Needs: pandoc on PATH, the rendered art in design/images (node tools/render_art.js).
Output: exports/All_Who_Enter.epub
"""
import datetime
import html
import re
import subprocess
import uuid
import zipfile
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
DESIGN = ROOT / "design"
OUT = ROOT / "exports" / "All_Who_Enter.epub"

TITLE = "All Who Enter"
SERIES = "The New Communion"
SERIES_NO = 1
AUTHOR = "Hakeem Emi"
IMPRINT = "Open Gate Press"
# Parts: (first chapter number, label, title)
PARTS = [(1, "Part One", "The Wrong Side of the Gate"), (6, "Part Two", "Entanglements"), (12, "Part Three", "The Job")]
LANG = "en"
BOOK_ID = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "open-gate-press/all-who-enter"))
MODIFIED = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

FONTS = [
    ("Cinzel", "normal", 400, "Cinzel_400Regular.ttf"),
    ("Cinzel", "normal", 700, "Cinzel_700Bold.ttf"),
    ("Cinzel Decorative", "normal", 700, "CinzelDecorative_700Bold.ttf"),
    ("EB Garamond", "normal", 400, "EBGaramond_400Regular.ttf"),
    ("EB Garamond", "italic", 400, "EBGaramond_400Regular_Italic.ttf"),
    ("EB Garamond", "normal", 600, "EBGaramond_600SemiBold.ttf"),
]

CSS = "\n".join(
    f'@font-face {{ font-family: "{fam}"; font-style: {style}; font-weight: {wt}; src: url("../fonts/{f}"); }}'
    for fam, style, wt, f in FONTS
) + """

body { font-family: "EB Garamond", Georgia, serif; line-height: 1.45; margin: 0 4%; }
p { margin: 0; text-indent: 1.35em; text-align: justify; hyphens: auto; -webkit-hyphens: auto; widows: 2; orphans: 2; }
p.first, p.after-break, .scene-break + p { text-indent: 0; }
em { font-style: italic; }

/* chapter openers */
.chapter-head { text-align: center; margin: 2.6em 0 2.2em 0; page-break-inside: avoid; }
.chapter-head .orn { width: 46%; max-width: 15em; margin: 0 auto 1.1em auto; display: block; }
.ch-num { font-family: "Cinzel", serif; font-weight: 400; font-size: 0.82em; letter-spacing: 0.32em;
          text-transform: uppercase; color: #8a5a2b; text-indent: 0; text-align: center; margin: 0 0 0.5em 0; }
h1.ch-title { font-family: "Cinzel Decorative", "Cinzel", serif; font-weight: 700; font-size: 1.85em;
              line-height: 1.2; margin: 0; text-align: center; }
.dropcap { float: left; font-family: "Cinzel Decorative", "Cinzel", serif; font-weight: 700; font-size: 3.4em;
           line-height: 0.82; margin: 0.06em 0.09em 0 0; color: #a8322a; }
.lead { font-variant: small-caps; letter-spacing: 0.04em; }

/* scene breaks */
.scene-break { text-align: center; margin: 1.1em 0 1.1em 0; page-break-inside: avoid; }
.scene-break img { width: 34%; max-width: 11em; }

/* front and back matter */
.center { text-align: center; text-indent: 0; }
.halftitle { margin-top: 35%; text-align: center; font-family: "Cinzel", serif; font-size: 1.5em; letter-spacing: 0.22em; }
.titlepage { text-align: center; }
.titlepage .t1 { font-family: "Cinzel", serif; font-weight: 700; letter-spacing: 0.35em; font-size: 1.25em; margin: 18% 0 0 0; text-indent: 0; text-align: center; color: #8a5a2b; }
.titlepage .t2 { font-family: "Cinzel Decorative", serif; font-weight: 700; font-size: 2.4em; line-height: 1.1; margin: 0.1em 0 0.3em 0; text-indent: 0; text-align: center; }
.titlepage .orn { width: 55%; max-width: 16em; margin: 0.4em auto; }
.titlepage .sub { font-style: italic; text-align: center; text-indent: 0; margin: 0.6em 0 2.2em 0; }
.titlepage .author { font-family: "Cinzel", serif; letter-spacing: 0.3em; font-size: 1.2em; text-align: center; text-indent: 0; }
.titlepage .logo { width: 22%; max-width: 6em; margin: 3.5em auto 0.4em auto; }
.titlepage .imprint { font-family: "Cinzel", serif; font-size: 0.7em; letter-spacing: 0.3em; text-align: center; text-indent: 0; color: #8a5a2b; }
.copyright { font-size: 0.78em; line-height: 1.4; margin-top: 2em; }
.copyright p { text-indent: 0; text-align: left; margin: 0 0 0.9em 0; }
.copyright .logo { width: 14%; max-width: 4em; margin: 1.5em 0 0 0; }
.epigraph { margin: 30% 8% 0 8%; }
.epigraph p { text-indent: 0; text-align: center; font-style: italic; font-size: 1.05em; }
.epigraph p.attr { font-style: normal; font-family: "Cinzel", serif; font-size: 0.75em; letter-spacing: 0.15em; margin-top: 1em; }
.fullimage { text-align: center; margin: 0; padding: 0; }
.fullimage img { max-width: 100%; max-height: 95vh; }
h2.section { font-family: "Cinzel", serif; font-weight: 700; letter-spacing: 0.25em; text-align: center; font-size: 1.15em; margin: 2.2em 0 1.4em 0; }
ol.toc { list-style: none; padding: 0; margin: 0 6%; }
ol.toc li { margin: 0 0 0.55em 0; text-indent: 0; }
ol.toc a { text-decoration: none; color: inherit; }
ol.toc .n { font-family: "Cinzel", serif; font-size: 0.78em; letter-spacing: 0.12em; color: #8a5a2b; display: inline-block; min-width: 2.2em; }
.endpage { margin-top: 25%; }
.endpage p { text-indent: 0; text-align: center; }
.endpage .big { font-family: "Cinzel Decorative", serif; font-size: 1.4em; margin: 0.6em 0; }
.about p { text-indent: 0; margin: 0 0 0.9em 0; }
.part { text-align: center; margin-top: 30%; page-break-before: always; }
.part .orn { width: 40%; max-width: 13em; margin: 0 auto 1.2em auto; display: block; }
.part .p-num { font-family: "Cinzel", serif; font-size: 0.9em; letter-spacing: 0.4em; text-transform: uppercase; color: #8a5a2b; text-indent: 0; text-align: center; margin: 0 0 0.6em 0; }
.part h1 { font-family: "Cinzel Decorative", "Cinzel", serif; font-weight: 700; font-size: 1.55em; line-height: 1.25; margin: 0 6%; }
ol.toc li.part-row { margin: 1.3em 0 0.6em 0; font-family: "Cinzel", serif; font-size: 0.85em; letter-spacing: 0.18em; color: #8a5a2b; text-transform: uppercase; }
.titlepage .series { font-family: "Cinzel", serif; font-size: 0.75em; letter-spacing: 0.3em; text-align: center; text-indent: 0; color: #8a5a2b; margin: 0.4em 0 2.2em 0; }
"""


def xhtml(title, body, body_class="", epub_type=""):
    cls = f' class="{body_class}"' if body_class else ""
    et = f' epub:type="{epub_type}"' if epub_type else ""
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{LANG}" xml:lang="{LANG}">
<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="../css/book.css"/></head>
<body{cls}{et}>
{body}
</body>
</html>
"""


def md_to_html(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    out = subprocess.run(["pandoc", "-f", "markdown+smart", "-t", "html5", "--wrap=none"],
                         input=md, capture_output=True, text=True, check=True).stdout
    return out


BREAK = '<div class="scene-break"><img src="../images/fleuron.png" alt="* * *"/></div>'


def dress_first_paragraph(p_inner):
    """Add a drop cap and a small-caps lead-in to the chapter's first paragraph."""
    m = re.match(r"([“‘\"']?)([A-Za-z])", p_inner)
    if not m:
        return p_inner
    cap = m.group(0)
    rest = p_inner[m.end():]
    # lead-in: rest of the first word plus up to three more, stopping at tags or punctuation
    words, i = 0, 0
    while i < len(rest):
        ch = rest[i]
        if ch == "<" or ch in ",.;:!?—–”’)":
            break
        if ch == " ":
            words += 1
            if words == 4:
                break
        i += 1
    lead, tail = rest[:i], rest[i:]
    lead_html = f'<span class="lead">{lead}</span>' if lead.strip() else lead
    return f'<span class="dropcap">{cap}</span>{lead_html}{tail}'


def chapter(md_path, idx):
    raw = md_path.read_text(encoding="utf-8")
    first, body = raw.split("\n", 1)
    m = re.match(r"#\s*Chapter\s+([A-Za-z-]+):\s*(.+)", first.strip())
    numword, ctitle = m.group(1), m.group(2).strip()
    body_html = md_to_html(body)
    body_html = re.sub(r"<hr\s*/?>", BREAK, body_html)
    # mark paragraphs that follow a scene break
    body_html = body_html.replace(BREAK + "\n<p>", BREAK + '\n<p class="after-break">')
    pm = re.search(r"<p>(.*?)</p>", body_html, flags=re.S)
    if pm:
        body_html = body_html[:pm.start()] + '<p class="first">' + dress_first_paragraph(pm.group(1)) + "</p>" + body_html[pm.end():]
    ctitle_html = html.escape(ctitle).replace("'", "’")
    head = (f'<section epub:type="chapter" role="doc-chapter" aria-labelledby="h{idx}">\n'
            f'<div class="chapter-head"><img class="orn" src="../images/fleuron.png" alt=""/>'
            f'<p class="ch-num">Chapter {numword}</p><h1 class="ch-title" id="h{idx}">{ctitle_html}</h1></div>\n')
    return numword, ctitle.replace("'", "’"), xhtml(f"Chapter {numword}: {ctitle}", head + body_html + "\n</section>", epub_type="bodymatter")


def main():
    chapters = sorted(p for p in MS.glob("[0-9][0-9]-*.md") if not p.name.startswith("00-"))
    files = {}  # path in OEBPS -> bytes/str
    manifest = []  # (id, href, media-type, properties)
    spine = []  # (idref, linear)

    def add(id_, href, mt, content, props="", in_spine=False, linear=True):
        files[href] = content
        manifest.append((id_, href, mt, props))
        if in_spine:
            spine.append((id_, linear))

    add("css", "css/book.css", "text/css", CSS)
    for fam, style, wt, f in FONTS:
        add("font-" + f.split(".")[0].lower(), f"fonts/{f}", "font/ttf", (DESIGN / "fonts" / f).read_bytes())

    def jpeg(png, max_w=None, q=88):
        im = Image.open(DESIGN / "images" / png).convert("RGB")
        if max_w and im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        b = BytesIO()
        im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
        return b.getvalue()

    add("cover-image", "images/cover.jpg", "image/jpeg", jpeg("cover-aww.png", 1600, 90), props="cover-image")
    add("map-image", "images/map.jpg", "image/jpeg", jpeg("map.png", 2400, 90))
    add("fleuron", "images/fleuron.png", "image/png", (DESIGN / "images" / "fleuron.png").read_bytes())
    add("logo", "images/logo.png", "image/png", (DESIGN / "images" / "logo-gate.png").read_bytes())

    # front matter
    add("cover", "text/cover.xhtml", "application/xhtml+xml",
        xhtml("Cover", '<div class="fullimage" epub:type="cover"><img src="../images/cover.jpg" alt="All Who Enter, by Hakeem Emi. Book One of The New Communion."/></div>'), in_spine=True)
    add("halftitle", "text/halftitle.xhtml", "application/xhtml+xml",
        xhtml("Half title", '<p class="halftitle">ALL WHO ENTER</p>', epub_type="frontmatter"), in_spine=True)
    add("titlepage", "text/title.xhtml", "application/xhtml+xml", xhtml("Title page", f"""<section class="titlepage" epub:type="titlepage">
<p class="t1">ALL WHO</p>
<p class="t2">Enter</p>
<div class="center"><img class="orn" src="../images/fleuron.png" alt=""/></div>
<p class="series">Book One of {SERIES}</p>
<p class="author">{AUTHOR.upper()}</p>
<div class="center"><img class="logo" src="../images/logo.png" alt="{IMPRINT}"/></div>
<p class="imprint">{IMPRINT.upper()}</p>
</section>""", epub_type="frontmatter"), in_spine=True)
    year = datetime.date.today().year
    add("copyright", "text/copyright.xhtml", "application/xhtml+xml", xhtml("Copyright", f"""<section class="copyright" epub:type="copyright-page">
<p><em>All Who Enter</em><br/>Book One of <em>{SERIES}</em></p>
<p>Copyright © {year} by {AUTHOR}. All rights reserved.</p>
<p>No part of this book may be reproduced, stored in a retrieval system, or transmitted in any form or by any means, electronic, mechanical, photocopying, recording or otherwise, without the prior written permission of the author, except for brief quotations in reviews.</p>
<p>This is a work of fiction. Names, characters, places and incidents are products of the author’s imagination or are used fictitiously. Any resemblance to actual persons, living or dead, events or locales is entirely coincidental.</p>
<p><strong>For adult readers (18+).</strong> This book contains explicit sexual content, depictions of slavery and human trafficking, violence and strong language. All characters depicted in sexual situations are adults.</p>
<p>Cover typography, map and ornaments by {IMPRINT}. Typeset in EB Garamond and Cinzel, used under the SIL Open Font License 1.1.</p>
<p>ISBN: to be assigned</p>
<p>Draft edition, {datetime.date.today().strftime('%B %Y')}</p>
<p>Published by {IMPRINT}</p>
<img class="logo" src="../images/logo.png" alt="{IMPRINT}"/>
</section>""", epub_type="frontmatter"), in_spine=True)
    add("epigraph", "text/epigraph.xhtml", "application/xhtml+xml", xhtml("Epigraph", """<section class="epigraph" epub:type="epigraph">
<p>“Every soul within the Communion is sovereign over itself, and no person shall be held as property by another.”</p>
<p class="attr">The Articles of the New Communion, Article I</p>
</section>""", epub_type="frontmatter"), in_spine=True)
    add("map", "text/map.xhtml", "application/xhtml+xml", xhtml("Map of Veranesse", """<section epub:type="frontmatter">
<h2 class="section">Veranesse</h2>
<div class="fullimage"><img src="../images/map.jpg" alt="Map of Veranesse: the Crescent at the top of the hill, the Merchant Quarter and the elevated rail below it, the Lowers along the harbour with the Underbelly sewers beneath, the River Sall to the east, and an inset of the Northern Line to Harrow Gap and Tamber."/></div>
</section>"""), in_spine=True)

    # chapters
    chap_meta = []
    part_meta = []  # (first chapter idx, label, title, href)
    for i, p in enumerate(chapters, 1):
        for start, plabel, ptitle in PARTS:
            if start == i:
                phref = f"text/part{len(part_meta) + 1}.xhtml"
                add(f"part{len(part_meta) + 1}", phref, "application/xhtml+xml", xhtml(f"{plabel}: {ptitle}", f"""<section class="part" epub:type="part" role="doc-part">
<img class="orn" src="../images/fleuron.png" alt=""/>
<p class="p-num">{plabel}</p>
<h1>{html.escape(ptitle)}</h1>
</section>""", epub_type="bodymatter"), in_spine=True)
                part_meta.append((i, plabel, ptitle, phref))
        numword, ctitle, doc = chapter(p, i)
        href = f"text/ch{i:02d}.xhtml"
        add(f"ch{i:02d}", href, "application/xhtml+xml", doc, in_spine=True)
        chap_meta.append((i, numword, ctitle, href))

    def part_at(i):
        return next((pm for pm in part_meta if pm[0] == i), None)
    toc_rows = []
    for i, _, t, h in chap_meta:
        pm = part_at(i)
        if pm:
            toc_rows.append(f'<li class="part-row"><a href="../{pm[3]}">{pm[1]} · {html.escape(pm[2])}</a></li>')
        toc_rows.append(f'<li><a href="../{h}"><span class="n">{i}</span> {html.escape(t)}</a></li>')
    toc_items = "\n".join(toc_rows)
    contents = xhtml("Contents", f"""<section epub:type="toc">
<h2 class="section">Contents</h2>
<ol class="toc">
<li><a href="../text/map.xhtml"><span class="n">✦</span> Map of Veranesse</a></li>
{toc_items}
<li><a href="../text/continues.xhtml"><span class="n">✦</span> The Story Continues</a></li>
<li><a href="../text/about.xhtml"><span class="n">✦</span> About the Author</a></li>
</ol>
</section>""")
    # contents goes right after the map in the spine
    files["text/contents.xhtml"] = contents
    manifest.insert([m[0] for m in manifest].index("map") + 1, ("contents", "text/contents.xhtml", "application/xhtml+xml", ""))
    spine.insert([s[0] for s in spine].index("map") + 1, ("contents", True))

    add("continues", "text/continues.xhtml", "application/xhtml+xml", xhtml("The Story Continues", """<section class="endpage" epub:type="backmatter">
<div class="center"><img class="orn" style="width:40%" src="../images/fleuron.png" alt=""/></div>
<p>Here ends Part Three.</p>
<p class="big">Tamber</p>
<p><em>The story continues.</em></p>
</section>"""), in_spine=True)
    add("about", "text/about.xhtml", "application/xhtml+xml", xhtml("About the Author", f"""<section class="about" epub:type="backmatter">
<h2 class="section">About the Author</h2>
<p>{AUTHOR} writes gaslamp fantasy for adult readers. <em>All Who Enter</em> is the first book of <em>{SERIES}</em>, and it is still being written.</p>
<div class="center"><img style="width:20%;max-width:5em;margin-top:2em" src="../images/logo.png" alt="{IMPRINT}"/></div>
</section>"""), in_spine=True)

    # navigation
    nav_rows = []
    for k, (start, plabel, ptitle, phref) in enumerate(part_meta):
        end = part_meta[k + 1][0] if k + 1 < len(part_meta) else len(chap_meta) + 1
        inner = "\n".join(f'<li><a href="{h[5:]}">Chapter {i}: {html.escape(t)}</a></li>' for i, _, t, h in chap_meta if start <= i < end)
        nav_rows.append(f'<li><a href="{phref[5:]}">{plabel}: {html.escape(ptitle)}</a>\n<ol>\n{inner}\n</ol></li>')
    nav_list = "\n".join(nav_rows)
    nav = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{LANG}" xml:lang="{LANG}">
<head><meta charset="utf-8"/><title>Contents</title><link rel="stylesheet" type="text/css" href="../css/book.css"/></head>
<body>
<nav epub:type="toc" id="toc" role="doc-toc"><h2 class="section">Contents</h2>
<ol>
<li><a href="map.xhtml">Map of Veranesse</a></li>
{nav_list}
<li><a href="continues.xhtml">The Story Continues</a></li>
<li><a href="about.xhtml">About the Author</a></li>
</ol></nav>
<nav epub:type="landmarks" id="landmarks" hidden=""><ol>
<li><a epub:type="cover" href="cover.xhtml">Cover</a></li>
<li><a epub:type="titlepage" href="title.xhtml">Title Page</a></li>
<li><a epub:type="toc" href="contents.xhtml">Contents</a></li>
<li><a epub:type="bodymatter" href="part1.xhtml">Begin Reading</a></li>
</ol></nav>
</body></html>
"""
    files["text/nav.xhtml"] = nav
    manifest.append(("nav", "text/nav.xhtml", "application/xhtml+xml", "nav"))

    ncx_points = [("map", "Map of Veranesse", "text/map.xhtml")]
    for i, _, t, h in chap_meta:
        pm = part_at(i)
        if pm:
            ncx_points.append((f"part{part_meta.index(pm) + 1}", f"{pm[1]}: {pm[2]}", pm[3]))
        ncx_points.append((f"ch{i:02d}", f"Chapter {i}: {t}", h))
    ncx_points += [("continues", "The Story Continues", "text/continues.xhtml"), ("about", "About the Author", "text/about.xhtml")]
    ncx = f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1" xml:lang="{LANG}">
<head><meta name="dtb:uid" content="{BOOK_ID}"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>{TITLE}</text></docTitle><docAuthor><text>{AUTHOR}</text></docAuthor>
<navMap>
""" + "\n".join(f'<navPoint id="np-{n}" playOrder="{k}"><navLabel><text>{html.escape(lbl)}</text></navLabel><content src="{src}"/></navPoint>'
                for k, (n, lbl, src) in enumerate(ncx_points, 1)) + "\n</navMap>\n</ncx>\n"
    files["toc.ncx"] = ncx
    manifest.append(("ncx", "toc.ncx", "application/x-dtbncx+xml", ""))

    man_xml = "\n".join(f'<item id="{i}" href="{h}" media-type="{mt}"' + (f' properties="{pr}"' if pr else "") + "/>" for i, h, mt, pr in manifest)
    spine_xml = "\n".join(f'<itemref idref="{i}"' + ("" if lin else ' linear="no"') + "/>" for i, lin in spine)
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="{LANG}">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">{BOOK_ID}</dc:identifier>
<dc:title id="title">{TITLE}</dc:title>
<meta refines="#title" property="title-type">main</meta>
<meta property="belongs-to-collection" id="series">{SERIES}</meta>
<meta refines="#series" property="collection-type">series</meta>
<meta refines="#series" property="group-position">{SERIES_NO}</meta>
<meta name="calibre:series" content="{SERIES}"/>
<meta name="calibre:series_index" content="{SERIES_NO}"/>
<dc:creator id="author">{AUTHOR}</dc:creator>
<meta refines="#author" property="role" scheme="marc:relators">aut</meta>
<dc:language>{LANG}</dc:language>
<dc:publisher>{IMPRINT}</dc:publisher>
<dc:subject>Fantasy</dc:subject>
<dc:subject>Gaslamp Fantasy</dc:subject>
<dc:subject>Adult Fiction</dc:subject>
<dc:description>Book One of The New Communion. A gaslamp fantasy for adult readers. An ironworker lands in Veranesse with eleven coppers, and the city that promised sovereignty for all turns out to be selling people in its own coal cars.</dc:description>
<dc:rights>Copyright © {datetime.date.today().year} {AUTHOR}. All rights reserved.</dc:rights>
<meta property="dcterms:modified">{MODIFIED}</meta>
<meta name="cover" content="cover-image"/>
<meta property="schema:accessMode">textual</meta>
<meta property="schema:accessMode">visual</meta>
<meta property="schema:accessModeSufficient">textual</meta>
<meta property="schema:accessibilityFeature">alternativeText</meta>
<meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityHazard">none</meta>
<meta property="schema:accessibilitySummary">Reflowable text with a navigable table of contents; images have text alternatives.</meta>
</metadata>
<manifest>
{man_xml}
</manifest>
<spine toc="ncx">
{spine_xml}
</spine>
<guide><reference type="cover" title="Cover" href="text/cover.xhtml"/><reference type="toc" title="Contents" href="text/contents.xhtml"/><reference type="text" title="Begin Reading" href="text/part1.xhtml"/></guide>
</package>
"""
    files["content.opf"] = opf

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
""", compress_type=zipfile.ZIP_DEFLATED)
        for href, content in files.items():
            data = content.encode("utf-8") if isinstance(content, str) else content
            z.writestr("OEBPS/" + href, data, compress_type=zipfile.ZIP_DEFLATED)
    print(f"built {OUT.relative_to(ROOT)}  ({OUT.stat().st_size / 1e6:.1f} MB, {len(chapters)} chapters)")


if __name__ == "__main__":
    main()
