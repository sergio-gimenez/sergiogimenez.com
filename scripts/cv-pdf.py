#!/usr/bin/env python3
"""Check the local Hugo CV in Chromium and optionally save its PDF."""

import argparse
import re
import shutil
import subprocess
import tomllib
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urljoin, urlsplit

import pymupdf
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE = tomllib.loads((ROOT / "config/_default/hugo.toml").read_text())["baseURL"]


def render(site):
    # Serve local files under the public URL so relative links work in the PDF.
    def local_file(route):
        url = urlsplit(route.request.url)
        path = (site / url.path.lstrip("/")).resolve()
        if path.is_dir():
            path /= "index.html"
        if url.netloc == urlsplit(BASE).netloc and path.is_relative_to(site) and path.is_file():
            route.fulfill(path=path)
        else:
            route.abort()

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        page = browser.new_page()
        page.route("**/*", local_file)
        page.goto(urljoin(BASE, "cv/"))
        # Load the screen fonts first, including the mono face used in page margins.
        page.evaluate("document.fonts.ready")
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        cv = page.locator(".cv-page")
        links = cv.locator("a:visible").evaluate_all("items => items.map(a => a.href)")
        text = cv.inner_text()
        pdf = page.pdf(prefer_css_page_size=True, tagged=True, outline=True)
        browser.close()
    return pymupdf.open(stream=pdf, filetype="pdf"), text, set(links)


def words(text):
    return Counter(re.findall(r"\w+", text.casefold()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, help="optional PDF path")
    args = parser.parse_args()
    with TemporaryDirectory() as site:
        subprocess.run(["hugo", "--minify", "--destination", site], cwd=ROOT, check=True)
        doc, text, links = render(Path(site).resolve())

    problems = []
    if len(doc) > 2:
        problems.append(f"CV now spans {len(doc)} pages. Review the page breaks.")
    for page in doc:
        if abs(page.rect.width - 595) > 1 or abs(page.rect.height - 842) > 1:
            problems.append(f"Page {page.number + 1} is not A4.")
    extracted = " ".join(page.get_text() for page in doc)
    # A long identifier may wrap without a space in the middle of the word.
    found = words(extracted)
    joined = extracted.casefold().replace("\n", "")
    missing = [w for w in words(text) - found if w in found or w not in joined]
    if missing:
        problems.append(f"Missing PDF text: {', '.join(missing[:10])}")
    targets = {link.get("uri") for page in doc for link in page.get_links()}
    if links - targets:
        problems.append(f"Missing PDF links: {', '.join(sorted(links - targets))}")

    if args.output:
        # Chromium can repeat the first heading of a new page in the outline.
        headings = set(text.splitlines())
        for i, (_, title, _) in enumerate(doc.get_toc()):
            half = title[:len(title) // 2]
            if title == half * 2 and half in headings and title not in headings:
                doc.set_toc_item(i, title=half)
        doc.save(args.output)
        print(f"Saved {args.output}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"CV OK · {len(doc)} A4 pages · {len(links)} distinct links · text preserved")


if __name__ == "__main__":
    main()
