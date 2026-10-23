#!/usr/bin/env python3
"""Validate the public routes and links of the generated academic site."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

DOMAIN = "https://minsuksung.com"
NAVIGATION = ["/", "/publications/", "/project/", "/cv/"]
PROFILES = [
    "https://orcid.org/0009-0007-2282-6873",
    "https://scholar.google.com/citations?user=_tRU3aIAAAAJ&hl=ko",
    "https://www.researchgate.net/profile/Minsuk-Sung?ev=hdr_xprf",
]
# The blog is disabled: none of these may be published.
RETIRED = ["/blog/", "/tags/", "/categories/", "/search/", "/page2/", "/feed.xml",
           "/MEMO/", "/screenshot.png", "/screenshot-layouts.png", "/staticman.yml"]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.resources = []
        self.canonical = None
        self.headings = 0
        self.title = ""
        self.in_title = False
        self.html = html
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag == "a":
            self.links.append(attributes.get("href", ""))
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonical = attributes.get("href")
        if tag in ["img", "script"] and attributes.get("src"):
            self.resources.append(attributes["src"])
        if tag == "link" and attributes.get("rel") == "stylesheet":
            self.resources.append(attributes.get("href", ""))
        if tag == "h1":
            self.headings += 1
        if tag == "title":
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def route_file(site, route):
    path = site / unquote(route).lstrip("/")
    if path.is_dir() or route.endswith("/"):
        return path / "index.html"
    if path.exists():
        return path
    return path / "index.html"


def validate(site):
    errors = []
    routes = NAVIGATION + ["/about/"]
    pages = {}
    for route in routes:
        path = route_file(site, route)
        if not path.is_file():
            errors.append(f"Missing public route: {route}")
            continue
        pages[route] = Page(path.read_text(encoding="utf-8"))

    for route in NAVIGATION:
        page = pages.get(route)
        if page is None:
            continue
        if page.canonical != DOMAIN + route:
            errors.append(f"Wrong canonical URL on {route}: {page.canonical}")
        if page.headings != 1:
            errors.append(f"Expected one primary heading on {route}, found {page.headings}")
        for destination in NAVIGATION:
            if destination not in page.links:
                errors.append(f"Missing navigation on {route}: {destination}")
        for resource in page.resources:
            destination = urlsplit(resource)
            if destination.path.startswith("/") and not destination.netloc:
                if not route_file(site, destination.path).is_file():
                    errors.append(f"Missing resource on {route}: {resource}")
            if "lunr" in resource:
                errors.append(f"Search is disabled but {route} loads {resource}")

    for route in ["/", "/cv/"]:
        page = pages.get(route)
        if page:
            for profile in PROFILES:
                if profile not in page.links:
                    errors.append(f"Missing academic profile on {route}: {profile}")

    for route, page in pages.items():
        for href in page.links:
            if not href:
                errors.append(f"Empty link on {route}")
                continue
            destination = urlsplit(href)
            if destination.scheme or destination.netloc or not destination.path.startswith("/"):
                continue
            if not route_file(site, destination.path).is_file():
                errors.append(f"Broken internal link on {route}: {href}")

    home = pages.get("/")
    if home and home.title.strip() != "Minsuk Sung · 성민석":
        errors.append(f"Unexpected home title: {home.title.strip()!r}")

    publications = pages.get("/publications/")
    if publications and publications.html.count('class="academic-publication"') < 14:
        errors.append("Publications page lists fewer entries than _data/publications.yml")
    if home and 'class="academic-news"' not in home.html:
        errors.append("Home page is missing the news section")

    cv = pages.get("/cv/")
    for pdf in ["/assets/cv/minsuk-sung-cv.pdf", "/assets/cv/minsuk-sung-cv-ko.pdf"]:
        if not (site / pdf.lstrip("/")).is_file():
            errors.append(f"Missing CV PDF: {pdf}")
        if cv and pdf not in cv.links:
            errors.append(f"CV page does not link {pdf}")

    for route in RETIRED:
        if route_file(site, route).is_file() or (site / route.lstrip("/")).is_file():
            errors.append(f"Retired or private route is published: {route}")

    sitemap = site / "sitemap.xml"
    if not sitemap.is_file() or DOMAIN not in sitemap.read_text(encoding="utf-8"):
        errors.append("Missing or outdated domain in sitemap.xml")
    elif "/blog/" in sitemap.read_text(encoding="utf-8"):
        errors.append("Retired blog routes listed in sitemap.xml")
    return sorted(set(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, nargs="?", default=Path("_site"))
    args = parser.parse_args()
    failures = validate(args.site)
    for failure in failures:
        print(f"FAIL: {failure}")
    if failures:
        raise SystemExit(1)
    print("PASS: academic routes, profiles, navigation, domain metadata, and retired blog routes")
