#!/usr/bin/env python3
"""Build one morning-paper edition (EPUB + single-page HTML preview) from an edition JSON.

Usage (from anywhere): python3 scripts/build_edition.py editions/YYYY-MM-DD.json

Reads config.json and fonts/ from the repository root and writes the EPUB, a browser
version and the download page into docs/, which GitHub Pages serves.

The edition JSON is written each morning by the curation step. This script only lays it
out: cover image, front page with a short market snapshot, briefs, Budapest pick, job, language
exercises (answers on the following page) and, when present, the quiz.
"""
import html
import io
import json
import sys
from datetime import date
from pathlib import Path

from ebooklib import epub
from PIL import Image, ImageDraw, ImageFont

CSS = """
body { font-family: Georgia, serif; line-height: 1.45; margin: 0 4%; }
h1 { font-size: 1.5em; line-height: 1.2; margin: 0.3em 0 0.5em; }
h2 { font-size: 1.05em; margin: 1.4em 0 0.3em; text-transform: uppercase; letter-spacing: 0.06em; }
p { margin: 0 0 0.8em; }
.mast { text-align: center; font-size: 1.7em; font-weight: bold; margin: 0.6em 0 0.1em; }
.tag { text-align: center; font-style: italic; margin: 0; }
.dateline { text-align: center; border-top: 2px solid #000; border-bottom: 1px solid #000;
            padding: 0.35em 0; margin: 0.7em 0 0.9em; font-size: 0.9em; }
.kicker { font-size: 0.8em; text-transform: uppercase; letter-spacing: 0.1em; margin: 1em 0 0; }
.note { border: 1px solid #000; padding: 0.6em 0.8em; margin: 1em 0; font-style: italic; }
.note b { font-style: normal; }
table { width: 100%; border-collapse: collapse; margin: 0.4em 0 0.8em; }
td { padding: 0.32em 0.2em; border-bottom: 1px solid #999; vertical-align: top; font-size: 0.95em; }
td.num { text-align: right; white-space: nowrap; }
td.day { font-weight: bold; white-space: nowrap; padding-right: 0.8em; }
.small { font-size: 0.85em; }
.sources { font-size: 0.85em; border-top: 1px solid #000; padding-top: 0.5em; margin-top: 1.2em; }
ol { padding-left: 1.3em; } li { margin-bottom: 0.7em; }
.turn { text-align: center; font-style: italic; margin-top: 1.5em; }
.toc p { margin: 0 0 0.3em; }
.asof { font-weight: normal; text-transform: none; letter-spacing: 0; font-size: 0.85em; }
table.snap td { font-size: 0.88em; padding: 0.18em 0.2em; }
h2 { margin-top: 1em; }
.sub { font-size: 0.85em; font-style: italic; }
.wx { text-align: center; margin-bottom: 0.6em; }
.otd { font-size: 0.92em; margin-top: 0.9em; }
.bank { border: 1px solid #000; padding: 0.4em 0.6em; text-align: center; font-weight: bold; }
.dialogue p { margin: 0 0 0.5em; }
.dialogue p.stage { font-style: italic; margin: 0.9em 0; }
"""

E = html.escape


def long_date(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{d.strftime('%A')} {d.day} {d.strftime('%B %Y')}"


def sources_html(sources) -> str:
    links = ", ".join(f'<a href="{E(u)}">{E(n)}</a>' for n, u in sources)
    return f'<p class="sources">Sources: {links}</p>'


def paras(items) -> str:
    return "".join(f"<p>{E(p)}</p>" for p in items)


def build_sections(ed: dict) -> list[tuple[str, str, str, str]]:
    """Return [(file_id, toc_title, front_page_label, body_html)] in reading order."""
    out = []
    for i, b in enumerate(ed["briefs"], 1):
        out.append((f"brief{i}", b["headline"], f'{b["kicker"]}: {b.get("short", b["headline"])}',
                    f'<p class="kicker">{E(b["kicker"])}</p><h1>{E(b["headline"])}</h1>{paras(b["body"])}'
                    f'<h2>Why it matters</h2>{paras(b["why"])}{sources_html(b["sources"])}'))
    bp = ed.get("budapest")
    if bp:
        out.append(("budapest", f'Budapest: {bp["headline"]}', f'Budapest: {bp.get("short", bp["headline"])}',
                    f'<p class="kicker">{E(bp["kicker"])}</p><h1>{E(bp["headline"])}</h1>'
                    f'<p><b>{E(bp["where"])}</b></p>{paras(bp["body"])}{sources_html(bp["sources"])}'))
    job = ed.get("job")
    if job:
        facts = "".join(f'<tr><td class="day">{E(k)}</td><td>{E(v)}</td></tr>' for k, v in job["facts"])
        out.append(("job", f'Job: {job["headline"]}', f'Job: {job.get("short", job["headline"])}',
                    f'<p class="kicker">{E(job["kicker"])}</p><h1>{E(job["headline"])}</h1>'
                    f'<p><b>{E(job["employer"])}</b></p><table>{facts}</table>'
                    f'<h2>Why it is worth a look</h2><p>{E(job["why"])}</p>{sources_html(job["sources"])}'))
    for i, lg in enumerate(ed.get("languages", []), 1):
        if lg.get("numbered", True):
            lines = "<ol>" + "".join(f"<li>{E(q)}</li>" for q in lg["lines"]) + "</ol>"
        else:
            lines = '<div class="dialogue">' + "".join(
                f'<p class="{"line" if q.startswith("—") else "stage"}">{E(q)}</p>' for q in lg["lines"]) + "</div>"
        bank = f'<p class="bank">{" &#160;·&#160; ".join(E(w) for w in lg["bank"])}</p>' if lg.get("bank") else ""
        les = lg.get("lesson")
        lesson = ""
        if les:
            ex = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a, b in les.get("examples", []))
            lesson = (f'<h2>{E(les.get("title", "Lesson"))}</h2>{paras(les.get("points", []))}'
                      + (f"<table>{ex}</table>" if ex else "") + "<h2>Your turn</h2>")
        ans = "".join(f"<li>{a}</li>" for a in lg["answers"])  # answers may carry <b>
        out.append((f"lang{i}", f'{lg["language"]} ({lg["level"]})', lg["language"],
                    f'<p class="kicker">{E(lg["language"])}, {E(lg["level"])}</p><h1>{E(lg["title"])}</h1>'
                    f'{lesson}<p>{E(lg["instruction"])}</p>{bank}{lines}'
                    + (f'<p>{E(lg["translate"])}</p>' if lg.get("translate") else "") + f''
                    f'<p class="turn">Answers on the next page</p>'))
        out.append((f"lang{i}a", f'{lg["language"]}: answers', "",
                    f'<p class="kicker">{E(lg["language"])}, answers</p><h1>{E(lg["title"])}</h1>'
                    f'<ol>{ans}</ol><p>Translation: <b>{E(lg["translate_answer"])}</b></p>'))
    quiz = ed.get("quiz")
    if quiz:
        qs = "".join(f"<li>{E(q)}</li>" for q in quiz["questions"])
        ans = "".join(f"<li>{E(a)}</li>" for a in quiz["answers"])
        out.append(("quiz", quiz["title"], quiz.get("short", quiz["title"]),
                    f'<p class="kicker">{E(quiz["label"])}</p><h1>{E(quiz["title"])}</h1><ol>{qs}</ol>'
                    f'<p class="turn">Answers on the next page</p>'))
        out.append(("quiza", f'{quiz["title"]}: answers', "",
                    f'<p class="kicker">Answers</p><h1>{E(quiz["title"])}</h1><ol>{ans}</ol>'))
    return out


def front_page(ed: dict, sections, link) -> str:
    h = [f'<p class="mast">{E(ed["paper_title"])}</p><p class="tag">{E(ed["tagline"])}</p>',
         f'<p class="dateline">{E(long_date(ed["date"]))}</p>', f'<p class="small wx">{E(ed["weather"])}'
         + (f'<br/>{E(ed["weather_home"])}' if ed.get("weather_home") else "") + "</p>"]
    note = ed.get("note")
    if note and note.get("text"):
        h.append(f'<p class="note"><b>From {E(note["from"])}:</b> {E(note["text"])}</p>')
    h.append('<h2>In today\'s paper</h2><div class="toc">')
    langs = [(fid, label) for fid, _, label, _ in sections if fid.startswith("lang") and label]
    for fid, _, label, _ in sections:
        if not label or fid.startswith("lang"):
            continue
        if fid == "quiz" and langs:
            h.append("<p>" + " and ".join(f'<a href="{link(f)}">{E(l)}</a>' for f, l in langs) + "</p>")
            langs = []
        h.append(f'<p><a href="{link(fid)}">{E(label)}</a></p>')
    if langs:
        h.append("<p>" + " and ".join(f'<a href="{link(f)}">{E(l)}</a>' for f, l in langs) + "</p>")
    h.append("</div>")
    snap = ed.get("snapshot")
    if snap:
        rows = "".join(
            f'<tr><td>{E(a)}{f" <span class=\"sub\">{E(sub)}</span>" if sub else ""}</td>'
            f'<td class="num">{E(b)}</td><td class="num">{E(c)}</td></tr>' for a, sub, b, c in snap["rows"])
        h.append(f'<h2>Markets <span class="asof">{E(snap["asof"])}</span></h2><table class="snap">{rows}</table>')
    otd = ed.get("on_this_day")
    if otd:
        h.append(f'<p class="otd"><b>On this day, {E(otd["year"])}:</b> {E(otd["text"])}</p>')
    return "".join(h)


def font(path, size):
    try:
        return ImageFont.truetype(str(path), size)
    except OSError:
        return ImageFont.load_default(size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur] if cur else lines


def make_cover(ed: dict, fonts: Path) -> bytes:
    W, H, M = 1072, 1448, 64  # Kobo Clara BW screen
    img = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(img)
    mast_path, bold, reg = fonts / "UnifrakturMaguntia-Book.ttf", fonts / "PT_Serif-Web-Bold.ttf", fonts / "PT_Serif-Web-Regular.ttf"
    size = 130
    while size > 50 and d.textlength(ed["paper_title"], font=font(mast_path, size)) > W - 2 * M:
        size -= 4
    y = 70
    d.text((W / 2, y), ed["paper_title"], font=font(mast_path, size), fill=0, anchor="ma")
    y += size + 34
    d.text((W / 2, y), ed["tagline"], font=font(reg, 30), fill=60, anchor="ma")
    y += 62
    d.line((M, y, W - M, y), fill=0, width=5)
    y += 16
    d.text((W / 2, y), long_date(ed["date"]), font=font(bold, 32), fill=0, anchor="ma")
    y += 56
    d.line((M, y, W - M, y), fill=0, width=2)
    y += 44
    lead = ed["briefs"][0]
    rest = [(b["kicker"], b["headline"]) for b in ed["briefs"][1:]]
    if ed.get("budapest"):
        rest.append((ed["budapest"]["kicker"], ed["budapest"]["headline"] + ", " + ed["budapest"]["where"]))
    if ed.get("job"):
        rest.append((ed["job"]["kicker"], ed["job"]["headline"] + ", " + ed["job"]["employer"]))
    d.text((M, y), lead["kicker"].upper(), font=font(bold, 24), fill=90)
    y += 42
    f_lead = font(bold, 66)
    for line in wrap(d, lead["headline"], f_lead, W - 2 * M):
        d.text((M, y), line, font=f_lead, fill=0)
        y += 80
    y += 10
    f_body = font(reg, 32)
    for line in wrap(d, lead.get("standfirst", ""), f_body, W - 2 * M):
        d.text((M, y), line, font=f_body, fill=40)
        y += 44
    y += 30
    f_h = font(bold, 42)
    for kicker, head in rest:
        d.line((M, y, W - M, y), fill=150, width=1)
        y += 26
        d.text((M, y), kicker.upper(), font=font(bold, 22), fill=90)
        y += 36
        for line in wrap(d, head, f_h, W - 2 * M):
            d.text((M, y), line, font=f_h, fill=0)
            y += 54
        y += 22
    d.line((M, H - 150, W - M, H - 150), fill=0, width=2)
    extras = [lg["language"] for lg in ed.get("languages", [])] + (["the quiz"] if ed.get("quiz") else [])
    f_x = font(reg, 28)
    if extras:
        d.text((M, H - 128), "Also inside: " + (", ".join(extras[:-1]) + " and " + extras[-1] if len(extras) > 1 else extras[0]), font=f_x, fill=40)
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=88)
    return buf.getvalue()


KEEP = 7  # editions kept on the download page

INDEX_CSS = ("body{font-family:Georgia,serif;margin:1.2em;font-size:1.3em;line-height:1.4}"
             "h1{font-size:1.3em;margin:0 0 .2em}a{color:#000}.today{font-size:1.15em;font-weight:bold;"
             "display:block;border:2px solid #000;padding:.7em;margin:1em 0;text-align:center}"
             "li{margin:.5em 0}.small{font-size:.8em}")


def write_index(site: Path, title: str) -> None:
    """Rebuild the download page from the EPUBs present, newest first, and prune old ones."""
    books = sorted(site.glob("paper-*.epub"), reverse=True)
    for old in books[KEEP:]:
        old.unlink()
        old.with_suffix(".html").unlink(missing_ok=True)
    books = books[:KEEP]
    if not books:
        return
    day = lambda b: long_date(b.stem.removeprefix("paper-"))
    older = "".join(f'<li><a href="{b.name}">{E(day(b))}</a></li>' for b in books[1:])
    (site / "index.html").write_text(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
        f'<meta name="viewport" content="width=device-width, initial-scale=1"/>'
        f'<meta name="robots" content="noindex, nofollow"/><title>{E(title)}</title>'
        f'<style>{INDEX_CSS}</style></head><body><h1>{E(title)}</h1>'
        f'<a class="today" href="{books[0].name}">Download today\'s paper<br/>{E(day(books[0]))}</a>'
        f'<p class="small"><a href="{books[0].with_suffix(".html").name}">Read it in the browser instead</a></p>'
        + (f"<p>Earlier editions</p><ul>{older}</ul>" if older else "") + "</body></html>",
        encoding="utf-8")
    (site / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (site / ".nojekyll").write_text("", encoding="utf-8")


def main(argv) -> int:
    root = Path(__file__).resolve().parent.parent
    ed = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    cfg = json.loads((root / "config.json").read_text(encoding="utf-8"))
    ed.setdefault("paper_title", cfg["paper_title"])
    ed.setdefault("tagline", cfg["tagline"])
    fonts = root / "fonts"
    out = Path(argv[1]) if len(argv) > 1 else root / "docs"
    out.mkdir(parents=True, exist_ok=True)
    sections = build_sections(ed)
    stem = f'paper-{ed["date"]}'

    book = epub.EpubBook()
    book.set_identifier(f'morning-paper-{ed["date"]}')
    book.set_title(f'{ed["paper_title"]}, {long_date(ed["date"])}')
    book.set_language("en")
    book.add_author(ed["paper_title"])
    book.set_cover("cover.jpg", make_cover(ed, fonts))
    css = epub.EpubItem(uid="css", file_name="style.css", media_type="text/css", content=CSS)
    book.add_item(css)

    def page(fid, title, body):
        c = epub.EpubHtml(title=title, file_name=f"{fid}.xhtml", lang="en")
        c.content = f"<html><body>{body}</body></html>"
        c.add_item(css)
        book.add_item(c)
        return c

    front = page("front", "Front page", front_page(ed, sections, lambda fid: f"{fid}.xhtml"))
    pages = [page(fid, t, body) for fid, t, _, body in sections]
    book.toc = [front] + pages
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.get_item_with_id("cover").is_linear = True
    book.spine = ["cover", front] + pages
    epub.write_epub(str(out / f"{stem}.epub"), book)

    body = front_page(ed, sections, lambda fid: f"#{fid}") + "".join(
        f'<hr/><section id="{fid}">{b}</section>' for fid, _, _, b in sections)
    (out / f"{stem}.html").write_text(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
        f'<meta name="viewport" content="width=device-width, initial-scale=1"/>'
        f'<meta name="robots" content="noindex, nofollow"/>'
        f'<title>{E(ed["paper_title"])}, {E(long_date(ed["date"]))}</title><style>{CSS}'
        f'body{{max-width:34em;margin:1.5em auto;padding:0 1em;background:#fff;color:#111}}'
        f'hr{{margin:2.2em 0;border:0;border-top:3px double #000}}</style></head><body>{body}</body></html>',
        encoding="utf-8")
    write_index(out, ed["paper_title"])
    print(f"built {out / (stem + '.epub')} with {len(pages) + 1} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
