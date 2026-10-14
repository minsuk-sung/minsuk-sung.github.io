#!/usr/bin/env python3
"""Validate the public routes and links of the generated academic site."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

DOMAIN = "https://minsuksung.com"
POSTS = [
    "/blog/random-seed/",
    "/blog/matplotlib-korean/",
    "/blog/hummingbot-what-is-market-making/",
    "/blog/hummingbot-what-is-arbitrage/",
    "/blog/hummingbot-what-is-cross-exchange-market-making/",
    "/blog/hummingbot-what-is-inventory-risk/",
    "/blog/hummingbot-Avellaneda-Stoikov/",
]
PROFILES = [
    "https://orcid.org/0009-0007-2282-6873",
    "https://scholar.google.com/citations?user=_tRU3aIAAAAJ&hl=ko",
    "https://www.researchgate.net/profile/Minsuk-Sung?ev=hdr_xprf",
]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.resources = []
        self.canonical = None
        self.headings = 0
        self.title = ""
        self.robots = ""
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
        if tag == "meta" and attributes.get("name") == "robots":
            self.robots = attributes.get("content", "")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if getattr(self, "in_title", False):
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
    routes = ["/", "/project/", "/blog/", "/cv/", "/about/", "/tags/", "/categories/", "/search/", "/page2/"] + POSTS
    pages = {}
    for route in routes:
        path = route_file(site, route)
        if not path.is_file():
            errors.append(f"Missing public route: {route}")
            continue
        pages[route] = Page(path.read_text(encoding="utf-8"))

    for route in ["/", "/project/", "/blog/", "/cv/"]:
        page = pages.get(route)
        if page is None:
            continue
        if page.canonical != DOMAIN + route:
            errors.append(f"Wrong canonical URL on {route}: {page.canonical}")
        if page.headings != 1:
            errors.append(f"Expected one primary heading on {route}, found {page.headings}")
        for destination in ["/", "/project/", "/blog/", "/cv/"]:
            if destination not in page.links:
                errors.append(f"Missing navigation on {route}: {destination}")
        for resource in page.resources:
            destination = urlsplit(resource)
            if destination.path.startswith("/") and not destination.netloc:
                if not route_file(site, destination.path).is_file():
                    errors.append(f"Missing resource on {route}: {resource}")

    for route in ["/", "/cv/"]:
        page = pages.get(route)
        if page:
            for profile in PROFILES:
                if profile not in page.links:
                    errors.append(f"Missing academic profile on {route}: {profile}")

    blog = pages.get("/blog/")
    if blog:
        for post in POSTS:
            if post not in blog.links:
                errors.append(f"Article missing from blog index: {post}")
        for destination in ["/tags/", "/categories/", "/search/", "/feed.xml"]:
            if destination not in blog.links:
                errors.append(f"Missing blog discovery link: {destination}")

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
    if home and any("lunr" in resource for resource in home.resources):
        errors.append("Search index should load lazily, not on the home page")
    legacy = pages.get("/page2/")
    if legacy and "noindex" not in legacy.robots:
        errors.append("Legacy /page2/ redirect must be noindex")
    for route in ["/MEMO/", "/screenshot.png", "/screenshot-layouts.png", "/staticman.yml"]:
        if route_file(site, route).is_file() or (site / route.lstrip("/")).is_file():
            errors.append(f"Private repository file published: {route}")
    sitemap = site / "sitemap.xml"
    if sitemap.is_file() and "/page2/" in sitemap.read_text(encoding="utf-8"):
        errors.append("Legacy /page2/ redirect listed in sitemap.xml")

    for filename in ["feed.xml", "sitemap.xml"]:
        path = site / filename
        if not path.is_file() or DOMAIN not in path.read_text(encoding="utf-8"):
            errors.append(f"Missing or outdated domain in {filename}")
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
    print(f"PASS: academic routes, profiles, discovery links, domain metadata, and {len(POSTS)} preserved articles")
