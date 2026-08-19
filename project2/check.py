#!/usr/bin/env python3
"""
check.py — Project 2's missing checker, built retroactively.

Grades a portfolio.html against concrete, real criteria — not opinion.
Each check either passes or fails against something actually present
(or absent) in the file. Score out of 20. PASS threshold: 16/20.

This is what should have gated the original build: the loop is
"write the page -> run this -> if FAIL, fix the specific named
issues -> rerun -> repeat until PASS." Since the page was built
directly, we're running it once now to see where it actually stands.
"""

import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup

TARGET = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("portfolio.html")


def check(html, soup):
    results = []  # (points, max_points, label, detail)

    # 1. Title present and non-generic
    title = soup.title.string.strip() if soup.title and soup.title.string else ""
    ok = bool(title) and title.lower() not in ("document", "untitled")
    results.append((2 if ok else 0, 2, "Real <title>", title or "(missing)"))

    # 2. Meta charset
    ok = bool(soup.find("meta", charset=True)) or bool(
        soup.find("meta", attrs={"http-equiv": re.compile("content-type", re.I)})
    )
    results.append((1 if ok else 0, 1, "Meta charset declared", "found" if ok else "missing"))

    # 3. Meta viewport (responsive requirement)
    viewport = soup.find("meta", attrs={"name": "viewport"})
    ok = viewport is not None and "width=device-width" in viewport.get("content", "")
    results.append((2 if ok else 0, 2, "Responsive viewport meta tag", "found" if ok else "missing"))

    # 4. Exactly one h1, present and non-empty
    h1s = soup.find_all("h1")
    ok = len(h1s) == 1 and h1s[0].get_text(strip=True) != ""
    results.append((2 if ok else 0, 2, "Exactly one non-empty <h1>", f"{len(h1s)} found"))

    # 5. Heading hierarchy doesn't skip levels (h1 -> h2 -> h3, no h1 -> h3)
    headings = [int(h.name[1]) for h in soup.find_all(re.compile("^h[1-6]$"))]
    skips = any(b - a > 1 for a, b in zip(headings, headings[1:]))
    results.append((1 if not skips else 0, 1, "No skipped heading levels", "clean" if not skips else "a level was skipped"))

    # 6. Semantic landmarks present: nav, header/section, footer
    has_nav = soup.find("nav") is not None
    has_footer = soup.find("footer") is not None
    has_sections = len(soup.find_all("section")) >= 3
    ok = has_nav and has_footer and has_sections
    results.append((2 if ok else 0, 2, "Semantic structure (nav/sections/footer)",
                     f"nav={has_nav}, sections={len(soup.find_all('section'))}, footer={has_footer}"))

    # 7. Real contact info present (email or tel link)
    mailto = soup.find("a", href=re.compile(r"^mailto:"))
    tel = soup.find("a", href=re.compile(r"^tel:"))
    ok = mailto is not None or tel is not None
    results.append((2 if ok else 0, 2, "Real contact method present",
                     "mailto/tel link found" if ok else "no direct contact link"))

    # 8. External links opening in new tab use rel=noopener (security)
    blank_links = soup.find_all("a", target="_blank")
    unsafe = [a for a in blank_links if "noopener" not in (a.get("rel") or [])]
    ok = len(blank_links) > 0 and len(unsafe) == 0
    results.append((2 if ok else 0, 2, "target=_blank links use rel=noopener",
                     f"{len(blank_links)} external links, {len(unsafe)} missing noopener"))

    # 9. Responsive: has at least one real @media query
    media_queries = re.findall(r"@media[^{]+\{", html)
    ok = len(media_queries) >= 2
    results.append((2 if ok else 0, 2, "Has responsive @media breakpoints", f"{len(media_queries)} found"))

    # 10. Images have alt text (if any images exist)
    imgs = soup.find_all("img")
    missing_alt = [i for i in imgs if not i.get("alt")]
    ok = len(imgs) == 0 or len(missing_alt) == 0
    detail = "no <img> tags used" if len(imgs) == 0 else f"{len(missing_alt)}/{len(imgs)} missing alt text"
    results.append((1 if ok else 0, 1, "Images have alt text (or none used)", detail))

    # 11. lang attribute on <html>
    ok = soup.html is not None and bool(soup.html.get("lang"))
    results.append((1 if ok else 0, 1, "lang attribute set on <html>", soup.html.get("lang") if ok else "missing"))

    # 12. Real project content, not placeholder text
    body_text = soup.get_text().lower()
    placeholder_markers = ["lorem ipsum", "your name here", "project name", "coming soon", "todo:"]
    hits = [m for m in placeholder_markers if m in body_text]
    ok = len(hits) == 0
    results.append((2 if ok else 0, 2, "No placeholder/lorem-ipsum content", "clean" if ok else f"found: {hits}"))

    return results


def main():
    if not TARGET.exists():
        print(f"FAIL — {TARGET} not found.")
        sys.exit(1)

    html = TARGET.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")

    results = check(html, soup)
    total = sum(r[0] for r in results)
    max_total = sum(r[1] for r in results)

    print(f"=== Checking {TARGET} ===\n")
    for points, max_points, label, detail in results:
        mark = "PASS" if points == max_points else ("PARTIAL" if points > 0 else "FAIL")
        print(f"  [{mark:7}] {label} ({points}/{max_points}) — {detail}")

    print(f"\nScore: {total}/{max_total}")
    verdict = "PASS" if total >= 16 else "FAIL"
    print(f"Verdict: {verdict}")

    if verdict == "FAIL":
        print("\nFix the failing/partial items above, then rerun.")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()