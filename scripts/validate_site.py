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
        self.alternates: dict[str, str] = {}
        self.canonical: str | None = None
        self.jsonld_buffer: list[str] | None = None
        self.html_lang: str | None = None
        self.html_dir: str | None = None
        self.h1_count = 0
        self.main_count = 0
        self.main_focusable_count = 0
        self.has_title = False
        self.has_description = False
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.html_lang = attrs.get("lang")
            self.html_dir = attrs.get("dir")
        if tag == "h1":
            self.h1_count += 1
        if tag == "a" and attrs.get("target", "").lower() == "_blank":
            rel_tokens = set(attrs.get("rel", "").lower().split())
            if not {"noopener", "noreferrer"}.issubset(rel_tokens):
                errors.append(f"{self.path}: target=_blank link must include rel=noopener noreferrer")
        if tag == "main":
            self.main_count += 1
            if attrs.get("tabindex") == "-1":
                self.main_focusable_count += 1
        if tag == "title":
            self.in_title = True
        if tag == "meta" and attrs.get("name", "").lower() == "description" and attrs.get("content", "").strip():
            self.has_description = True
        if tag == "link" and attrs.get("rel", "").lower() == "canonical":
            self.canonical = attrs.get("href")
        if tag == "link" and "alternate" in attrs.get("rel", "").lower().split() and attrs.get("hreflang") and attrs.get("href"):
            self.alternates[attrs["hreflang"].lower()] = attrs["href"]
        if tag == "img" and not attrs.get("alt", "").strip():
            errors.append(f"{self.path}: image is missing meaningful alt text")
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
        if self.in_title and data.strip():
            self.has_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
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
        relative_page = page.relative_to(ROOT).as_posix()
        if not parser.html_lang:
            errors.append(f"{relative_page}: missing html lang attribute")
        if not parser.has_title:
            errors.append(f"{relative_page}: missing page title")

        if relative_page.startswith(("fa/", "en/")):
            expected_dir = "rtl" if relative_page.startswith("fa/") else "ltr"
            if parser.html_dir != expected_dir:
                errors.append(f"{relative_page}: expected dir={expected_dir}, found {parser.html_dir}")
            if parser.h1_count != 1:
                errors.append(f"{relative_page}: expected exactly one h1, found {parser.h1_count}")
            if parser.main_count != 1:
                errors.append(f"{relative_page}: expected exactly one main landmark, found {parser.main_count}")
            if parser.main_focusable_count != 1:
                errors.append(f"{relative_page}: main landmark must be focusable for skip navigation")
            expected_canonical = "https://hashemiamir480-boop.github.io/personal-website/" + relative_page.replace("index.html", "")
            if parser.canonical != expected_canonical:
                errors.append(f"{relative_page}: canonical URL mismatch; expected {expected_canonical}, found {parser.canonical}")
            source = page.read_text(encoding="utf-8")
            if 'class="no-js"' not in source or 'classList.replace("no-js","js")' not in source:
                errors.append(f"{relative_page}: missing progressive-enhancement JavaScript state")
            if 'key==="Escape"&&' not in source or 'classList.contains("open")' not in source:
                errors.append(f"{relative_page}: Escape handler must act only on an open navigation menu")
            for metadata in ('property="og:title"', 'property="og:description"', 'property="og:url"', 'property="og:image"', 'name="twitter:card"'):
                if metadata not in source:
                    errors.append(f"{relative_page}: missing social metadata {metadata}")
        if relative_page != "404.html" and not parser.has_description:
            errors.append(f"{relative_page}: missing meta description")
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


    # Require reciprocal fa/en language links on all public localized pages.
    origin = "https://hashemiamir480-boop.github.io/personal-website/"
    pairs = [
        ("fa/index.html", "en/index.html", "fa/", "en/"),
        *[(f"fa/{file}", f"en/{file}", f"fa/{file}", f"en/{file}")
          for file in ("about.html", "skills.html", "courses.html", "projects.html", "contact.html")],
    ]
    for fa_page, en_page, fa_route, en_route in pairs:
        for relative, expected_fa, expected_en in (
            (fa_page, origin + fa_route, origin + en_route),
            (en_page, origin + fa_route, origin + en_route),
        ):
            parser = parsed.get((ROOT / relative).resolve())
            if parser is None:
                errors.append(f"{relative}: localized page is missing")
                continue
            if parser.alternates.get("fa") != expected_fa:
                errors.append(f"{relative}: incorrect or missing hreflang=fa")
            if parser.alternates.get("en") != expected_en:
                errors.append(f"{relative}: incorrect or missing hreflang=en")

    # Ensure each localized content page can be discovered from its language homepage.
    for homepage, expected in (
        ("fa/", tuple(f"fa/{file}" for file in ("index.html", "about.html", "skills.html", "courses.html", "projects.html", "contact.html"))),
        ("en/", tuple(f"en/{file}" for file in ("index.html", "about.html", "skills.html", "courses.html", "projects.html", "contact.html"))),
    ):
        start = (ROOT / homepage / "index.html").resolve()
        reachable = {start}
        queue = [start]
        while queue:
            current = queue.pop(0)
            current_parser = parsed.get(current)
            if not current_parser:
                continue
            for raw in current_parser.references:
                target, _fragment = resolve_local(current, raw)
                if target and target.suffix.lower() == ".html" and target.resolve() in parsed and target.resolve() not in reachable:
                    reachable.add(target.resolve())
                    queue.append(target.resolve())
        for relative in expected:
            if (ROOT / relative).resolve() not in reachable:
                errors.append(f"{relative}: orphaned from {homepage} homepage navigation")

    sitemap = ROOT / "sitemap.xml"
    if sitemap.exists():
        try:
            sitemap_root = ET.parse(sitemap).getroot()
            sitemap_urls = set()
            for item in sitemap_root.findall(".//{*}loc"):
                location = item.text or ""
                sitemap_urls.add(location)
                url_path = unquote(urlsplit(location).path)
                prefix = "/personal-website/"
                if url_path.startswith(prefix):
                    url_path = url_path[len(prefix):]
                else:
                    url_path = url_path.lstrip("/")
                target = ROOT / url_path
                if url_path.endswith("/") or not url_path:
                    target = target / "index.html"
                if not target.is_file():
                    errors.append(f"sitemap.xml: listed page does not exist: {location}")

            expected_sitemap = {origin + lang + "/" + ("" if file == "index.html" else file) for lang in ("fa", "en") for file in ("index.html", "about.html", "skills.html", "courses.html", "projects.html", "contact.html")}
            for missing in sorted(expected_sitemap - sitemap_urls):
                errors.append(f"sitemap.xml: required localized URL is missing: {missing}")
            for url_node in sitemap_root.findall(".//{*}url"):
                loc_node = url_node.find("{*}loc")
                if loc_node is None or not (loc_node.text or "").strip():
                    errors.append("sitemap.xml: url entry is missing loc")
                    continue
                loc = (loc_node.text or "").strip()
                alternates = {
                    node.attrib.get("hreflang", "").lower(): node.attrib.get("href", "")
                    for node in url_node.findall("{*}link")
                    if node.attrib.get("rel") == "alternate"
                }
                if alternates.get("fa") not in sitemap_urls or alternates.get("en") not in sitemap_urls:
                    errors.append(f"sitemap.xml: {loc} must reference fa/en URLs also listed in the sitemap")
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
        if ".no-js nav.links" not in content or ".no-js .menu-btn" not in content:
            errors.append("css/style.css: missing no-JavaScript navigation fallback")

    contact_card = ROOT / "contact.vcf"
    if not contact_card.is_file():
        errors.append("contact.vcf is missing")
    else:
        card = contact_card.read_text(encoding="utf-8")
        for required in ("BEGIN:VCARD", "VERSION:3.0", "FN:Amir Ahmad Hashemi", "EMAIL;TYPE=INTERNET:", "TEL;TYPE=CELL:", "END:VCARD"):
            if required not in card:
                errors.append(f"contact.vcf: missing {required}")

    required_pages = [f"{lang}/{file}" for lang in ("fa", "en") for file in ("index.html", "about.html", "skills.html", "courses.html", "projects.html", "contact.html")]
    for relative in required_pages:
        target = ROOT / relative
        if not target.is_file():
            errors.append(f"required localized page is missing: {relative}")
            continue
        source = target.read_text(encoding="utf-8")
        for destination in ("about.html", "skills.html", "courses.html", "projects.html", "contact.html"):
            if "href=" + chr(34) + destination + chr(34) not in source:
                errors.append(f"{relative}: navigation is missing {destination}")
    if errors:
        print("Static site validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"Static site validation passed: {len(html_files)} HTML pages checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
