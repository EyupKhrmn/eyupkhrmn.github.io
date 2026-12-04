#!/usr/bin/env python3
"""Offline site check: HTML well-formedness and internal links.

Usage (from the repository root):  python3 tools/check_site.py

- Every start tag must be closed in the right order (void elements excepted).
- No duplicate id attributes within a page.
- Every internal href/src ("/path/", "/file.css", "#anchor", "/path/#anchor")
  must resolve to a file in the repo, and the #anchor must exist as an id there.
- Links inside HTML comments are ignored. Files under apps/_template/ are only
  checked for well-formedness, because their links contain the __APP_SLUG__ placeholder.
Exit code 0 = all good, 1 = problems found. Needs no network.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent.parent
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.ids, self.links = [], [], {}, []
        self.has_doctype = False
        self.html_lang = None
        self.title_count = 0
        self.h1_count = 0

    def handle_decl(self, decl):
        if decl.lower() == "doctype html":
            self.has_doctype = True

    def handle_starttag(self, tag, attrs):
        self._attrs(tag, attrs)
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):  # <path ... /> inside SVG
        self._attrs(tag, attrs)

    def _attrs(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_lang = a.get("lang")
        if tag == "title":
            self.title_count += 1
        if tag == "h1":
            self.h1_count += 1
        if "id" in a:
            if a["id"] in self.ids:
                self.errors.append(f"line {self.getpos()[0]}: duplicate id '{a['id']}'")
            self.ids[a["id"]] = self.getpos()[0]
        for key in ("href", "src"):
            if a.get(key) is not None and tag in ("a", "link", "script", "img", "source"):
                self.links.append((a[key], self.getpos()[0], tag, a.get("rel")))

    def handle_endtag(self, tag):
        line = self.getpos()[0]
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"line {line}: stray </{tag}>")
            return
        open_tag, open_line = self.stack[-1]
        if open_tag == tag:
            self.stack.pop()
        else:
            self.errors.append(f"line {line}: </{tag}> closes <{open_tag}> opened on line {open_line}")
            # recover: pop until we find the tag
            names = [t for t, _ in self.stack]
            if tag in names:
                while self.stack and self.stack[-1][0] != tag:
                    self.stack.pop()
                self.stack.pop()


def target_for(path_part, current):
    """Map a URL path to a file in the repo."""
    if path_part == "":
        return current
    if path_part.startswith("/"):
        p = ROOT / unquote(path_part).lstrip("/")
    else:
        p = (current.parent / unquote(path_part)).resolve()
    if path_part.endswith("/") or p.is_dir():
        p = p / "index.html"
    return p


def main():
    pages = {}
    problems = []
    html_files = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)
    for f in html_files:
        parser = Page()
        parser.feed(f.read_text(encoding="utf-8"))
        parser.close()
        rel = f.relative_to(ROOT)
        errs = list(parser.errors)
        for tag, line in parser.stack:
            errs.append(f"line {line}: <{tag}> never closed")
        if not parser.has_doctype:
            errs.append("missing <!doctype html>")
        if not parser.html_lang:
            errs.append("missing <html lang>")
        if parser.title_count != 1:
            errs.append(f"expected 1 <title>, found {parser.title_count}")
        if parser.h1_count != 1:
            errs.append(f"expected 1 <h1>, found {parser.h1_count}")
        problems += [f"{rel}: {e}" for e in errs]
        pages[f.resolve()] = parser

    link_count = 0
    for f, parser in pages.items():
        rel = f.relative_to(ROOT)
        if rel.parts[:2] == ("apps", "_template"):
            continue
        for url, line, tag, rel_attr in parser.links:
            parts = urlsplit(url)
            if parts.scheme or url.startswith("//"):
                continue  # external (https:, mailto:)
            link_count += 1
            target = target_for(parts.path, f)
            if not target.exists():
                problems.append(f"{rel}:{line}: broken link {url!r} (no {target.relative_to(ROOT)})")
                continue
            if parts.fragment:
                tp = pages.get(target.resolve())
                if tp is None or parts.fragment not in tp.ids:
                    problems.append(f"{rel}:{line}: missing anchor {url!r}")

    if not (ROOT / "app-ads.txt").is_file():
        problems.append("app-ads.txt is missing")
    if not (ROOT / ".nojekyll").is_file():
        problems.append(".nojekyll is missing")

    print(f"Checked {len(html_files)} HTML files and {link_count} internal links.")
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: all pages well-formed, all internal links and anchors resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
