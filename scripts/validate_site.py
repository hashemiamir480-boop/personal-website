#!/usr/bin/env python3
"""Dependency-free checks for the static personal website."""
from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}
SKIP_SCHEMES = {"http", "https", "mailto", "tel", "javascript", "data"}
errors: list[str] = []


class PageParser(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.stack: list[str] = []
        self.ids: set[str] = set()
        self.references: list[str] = []
        self.jsonld_buffer: list[str] | None = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                errors.append(f"{self.path}: duplicate id: {element_id}")
            self.ids.add(element_id)
        for key in ("href", "src", "poster", "action"):
            value = attrs.get(key)
            if value:
                self.references.append(value)
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.jsonld_buffer = []

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if self.jsonld_buffer is not None:
            self.jsonld_buffer.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.jsonld_buffer is not None:
            raw = "".join(self.jsonld_buffer).strip()
            try:
                json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{self.path}: invalid JSON-LD: {exc}")
            self.jsonld_buffer = None
        if tag in VOID:
            return
        if not self.stack:
            errors.append(f"{self.path}: unexpected closing tag </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
            return
        if tag in self.stack:
            errors.append(f"{self.path}: mismatched closing tag </{tag}>; expected </{self.stack[-1]}>")
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
        else:
            errors.append(f"{self.path}: closing tag </{tag}> has no opening tag")


def resolve_local(page: Path, raw: str) -> tuple[Path | None, str]:
    parts = urlsplit(raw)
    if parts.scheme.lower() in SKIP_SCHEMES or parts.netloc:
        return None, parts.fragment
    target = unquote(parts.path)
    if not target:
        path = page
    elif target.startswith("/"):
        path = ROOT / target.lstrip("/")
    else:
        path = page.parent / target
    path = path.resolve()
    if path.is_dir() or str(parts.path).endswith("/"):
        path = path / "index.html"
    return path, parts.fragment


def main() -> int:
    html_files = sorted(ROOT.rglob("*.html"))
    if not html_files:
        errors.append("No HTML pages found")
    parsed: dict[Path, PageParser] = {}

    for page in html_files:
        parser = PageParser(page.relative_to(ROOT))
        try:
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
        except Exception as exc:
            errors.append(f"{page.relative_to(ROOT)}: HTML parse error: {exc}")
        if parser.stack:
            errors.append(f"{page.relative_to(ROOT)}: unclosed tags: {', '.join(parser.stack)}")
        parsed[page.resolve()] = parser

    for page, parser in parsed.items():
        for raw in parser.references:
            target, fragment = resolve_local(page, raw)
            if target is None:
                continue
            if not target.exists():
                errors.append(f"{page.relative_to(ROOT)}: missing local target: {raw}")
                continue
            if fragment and target.suffix.lower() == ".html":
                target_parser = parsed.get(target.resolve())
                if target_parser and fragment not in target_parser.ids:
                    errors.append(f"{page.relative_to(ROOT)}: missing fragment #{fragment} in {target.relative_to(ROOT)}")

    sitemap = ROOT / "sitemap.xml"
    if sitemap.exists():
        try:
            ET.parse(sitemap)
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml: invalid XML: {exc}")
    else:
        errors.append("sitemap.xml is missing")

    robots = ROOT / "robots.txt"
    if not robots.exists() or "sitemap.xml" not in robots.read_text(encoding="utf-8"):
        errors.append("robots.txt is missing its sitemap reference")

    css = ROOT / "css" / "style.css"
    if css.exists():
        content = css.read_text(encoding="utf-8")
        if content.count("{") != content.count("}"):
            errors.append("css/style.css: unbalanced curly braces")

    if errors:
        print("Static site validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"Static site validation passed: {len(html_files)} HTML pages checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
