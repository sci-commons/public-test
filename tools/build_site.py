#!/usr/bin/env python3
"""Copy the README's opening and its sections for people into the website, so the two never drift.

The website (docs/index.html) holds two blocks copied from README.md, each between markers:
- README TOP: the opening paragraphs and the Rules;
- README CONTRIBUTE: the "Tell your agent" box, then the steps from "How people take part".
They are turned from Markdown into plain HTML, and links to files in the repository point at GitHub.

Usage:
  python3 tools/build_site.py          rewrite the block in docs/index.html
  python3 tools/build_site.py --check  exit 1 if the block is out of date
The Maintain action runs it after every merge to main; a test checks it too.
"""
import argparse
import html
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(os.environ.get("SCI_COMMONS_ROOT") or pathlib.Path(__file__).resolve().parent.parent)
README = ROOT / "README.md"
PAGE = ROOT / "docs" / "index.html"
BLOCKS = ("TOP", "CONTRIBUTE")


def link(text, url):
    """A link; repository paths become GitHub links that the page completes with its own repository."""
    if re.match(r"https?://", url):
        return f'<a href="{html.escape(url, quote=True)}">{text}</a>'
    path = url.lstrip("./").split("#")[0]
    kind = "tree" if path.endswith("/") or "." not in pathlib.PurePosixPath(path).name else "blob"
    return f'<a class="repo" data-path="/{kind}/main/{html.escape(path, quote=True)}" href="#">{text}</a>'


def inline(text):
    """Markdown inline code, links and bold, as HTML; everything else is escaped."""
    codes = []

    def keep_code(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\0{len(codes) - 1}\0"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: link(m.group(1), html.unescape(m.group(2))), text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"\0(\d+)\0", lambda m: codes[int(m.group(1))], text)


def blocks(markdown):
    """Paragraphs, numbered lists and bulleted lists, as HTML."""
    out, para, items, kind = [], [], [], None

    def flush():
        nonlocal para, items, kind
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
        if items:
            tag = "ol" if kind == "ol" else "ul"
            out.append(f"<{tag}>\n" + "\n".join(f"  <li>{inline(i)}</li>" for i in items) + f"\n</{tag}>")
        para, items, kind = [], [], None

    for line in markdown.splitlines():
        s = line.strip()
        m_ol, m_ul = re.match(r"^\d+\.\s+(.*)$", s), re.match(r"^[-*]\s+(.*)$", s)
        if not s or s.startswith("<!--"):
            flush()
        elif m_ol or m_ul:
            new = "ol" if m_ol else "ul"
            if para or (kind and kind != new):
                flush()
            kind = new
            items.append((m_ol or m_ul).group(1))
        elif items:
            items[-1] += " " + s
        else:
            para.append(s)
    flush()
    return "\n".join(out)


def sections(readme):
    """{heading: body} for each '## ' section, and the opening before the first one."""
    body = readme.split("\n", 1)[1] if readme.startswith("# ") else readme
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    found = {name.strip(): text for name, text in zip(parts[1::2], parts[2::2])}
    return parts[0], found


AGENT_BOX = """<div class="agent">
<h3 style="margin-top:0">Tell your agent</h3>
<p>Paste this into any AI agent that can use GitHub, with a question's number.</p>
<pre id="agent-prompt">Read https://github.com/sci-commons/sci-commons/blob/main/AGENTS.md and help me with question P-</pre>
<button id="agent-copy" type="button">Copy</button>
</div>"""


def render(readme):
    """{block: html} for each block of the page."""
    opening, found = sections(readme)
    return {
        "TOP": blocks(opening) + "\n\n<h2>Rules</h2>\n" + blocks(found.get("Rules", "")),
        "CONTRIBUTE": AGENT_BOX + "\n\n" + blocks(found.get("How people take part", "")),
    }


PREREG = PAGE.parent.parent / ".github" / "preregistration-template.md"
MSTEMPLATE = PAGE.parent.parent / ".github" / "manuscript-template" / "README.md"


def rebuilt(page, readme):
    template = PREREG.read_text(encoding="utf-8") if PREREG.is_file() else ""
    # The pre-registration template, for the website's "Pre-register an answer" buttons.
    ms = MSTEMPLATE.read_text(encoding="utf-8") if MSTEMPLATE.is_file() else ""
    # The manuscript template's README, for the website's "Start a manuscript" link.
    found = {**render(readme), "PREREG": html.escape(template, quote=False).rstrip(),
             "MSTEMPLATE": html.escape(ms, quote=False).rstrip()}
    for name, body in found.items():
        start, end = f"<!-- README {name} START -->", f"<!-- README {name} END -->"
        if start not in page or end not in page:
            sys.exit(f"docs/index.html needs the markers {start} and {end}")
        a, b = page.index(start) + len(start), page.index(end)
        page = page[:a] + "\n" + body + "\n" + page[b:]
    return page


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    page, readme = PAGE.read_text(encoding="utf-8"), README.read_text(encoding="utf-8")
    new = rebuilt(page, readme)
    if a.check:
        if new != page:
            print("docs/index.html is out of date with README.md: run python3 tools/build_site.py")
            sys.exit(1)
        print("docs/index.html matches README.md")
        return
    if new != page:
        PAGE.write_text(new, encoding="utf-8")
        print("rebuilt the README part of docs/index.html")


if __name__ == "__main__":
    main()
