#!/usr/bin/env python3
"""Read a published description WITHOUT its code (owner's rule of 3
December 2026: public ideas from their descriptions; no code is looked at
or copied, "including code snippets shown on the Wiki or in papers").

Downloads one page of the Chess Programming Wiki (or an arXiv abstract
page) and prints its prose only. Every code block, inline code fragment
and formula-as-code is cut out before anything is shown and replaced by
"[code removed]", so whoever reads the output never sees a snippet.

Usage:
  python3 -I sources/read_page.py <address>              list the page's sections
  python3 -I sources/read_page.py <address> <word> ...   print the sections whose
                                                         heading contains a word
  python3 -I sources/read_page.py <address> --all        print everything

Only the two sites named below are read; any other address is refused
here, and code hosts are refused by the fence in any case.
"""

import html.parser
import re
import subprocess
import sys

ALLOWED = re.compile(r"^https://(?:www\.)?(?:chessprogramming\.org|arxiv\.org)/[\w%./:()'+,-]*$")
SKIP_TAGS = {"pre", "code", "script", "style", "syntaxhighlight", "source", "tt", "kbd", "samp", "math", "noscript"}
SKIP_CLASSES = ("mw-highlight", "mw-code", "syntaxhighlight", "mw-editsection", "navbox", "toc", "reference", "printfooter",
                "catlinks", "mw-jump-link", "noprint")
HEADINGS = {"h1", "h2", "h3", "h4"}
BLOCKS = {"p", "li", "dd", "dt", "tr", "div", "br", "ul", "ol", "table", "blockquote"}
VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "area", "base", "col", "embed", "param", "track"}


class Prose(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []        # (tag, skipped?)
        self.skipping = 0
        self.removed = 0
        self.sections = [["(top of the page)", []]]
        self.heading = None

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag == "br" and not self.skipping:
                self.text("\n")
            return
        cls = dict(attrs).get("class") or ""
        skip = tag in SKIP_TAGS or any(c in cls for c in SKIP_CLASSES)
        self.stack.append((tag, skip))
        if skip:
            if not self.skipping and (tag in SKIP_TAGS and tag not in ("script", "style", "noscript")):
                self.removed += 1
                self.text(" [code removed] ")
            self.skipping += 1
        elif not self.skipping:
            if tag in HEADINGS:
                self.heading = []
            elif tag in BLOCKS:
                self.text("\n")

    def handle_endtag(self, tag):
        while self.stack:
            t, skip = self.stack.pop()
            if skip:
                self.skipping -= 1
            if t == tag:
                break
        if tag in HEADINGS and self.heading is not None and not self.skipping:
            title = " ".join("".join(self.heading).split())
            self.heading = None
            if title:
                self.sections.append([title, []])
        elif tag in BLOCKS and not self.skipping:
            self.text("\n")

    def handle_data(self, data):
        if self.skipping:
            return
        if self.heading is not None:
            self.heading.append(data)
        else:
            self.text(data)

    def text(self, data):
        self.sections[-1][1].append(data)


def tidy(parts):
    lines = [" ".join(line.split()) for line in "".join(parts).split("\n")]
    out = []
    for line in lines:
        if line or (out and out[-1]):
            out.append(line)
    return "\n".join(out).strip()


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        print(__doc__)
        return 1
    address = args[0]
    if not ALLOWED.match(address):
        print("Refused: only pages of chessprogramming.org and arxiv.org are read by this tool.")
        return 2
    got = subprocess.run(["curl", "-sSL", "--fail", "--max-time", "60", address], capture_output=True)
    if got.returncode != 0:
        print("Could not fetch the page: %s" % got.stderr.decode(errors="replace").strip())
        return 1
    page = got.stdout.decode("utf-8", errors="replace")
    # Only the article itself, not the site's menus.
    start = page.find('id="mw-content-text"')
    if start >= 0:
        page = page[page.rfind("<", 0, start):]
    parser = Prose()
    parser.feed(page)
    sections = [(title, tidy(parts)) for title, parts in parser.sections]
    words = [w.lower() for w in args[1:] if not w.startswith("--")]
    print("PAGE %s (%d sections; %d code blocks or fragments removed before display)" % (address, len(sections), parser.removed))
    if "--all" not in args and not words:
        for title, body in sections:
            print("  %-60s %6d characters" % (title[:60], len(body)))
        return 0
    for title, body in sections:
        if "--all" in args or any(w in title.lower() for w in words):
            print("\n== %s ==\n%s" % (title, body))
    return 0


if __name__ == "__main__":
    sys.exit(main())
