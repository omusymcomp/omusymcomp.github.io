"""Check generated Hugo pages and local assets before deployment (stdlib only)."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit, unquote

ROOT = (Path(__file__).resolve().parents[1] / "public").resolve()
ORIGIN = "https://omusymcomp.github.io"
HOST = urlsplit(ORIGIN).netloc
CSS_URL = re.compile(r"""url\(\s*["']?([^"')]+?)["']?\s*\)|@import\s+["']([^"']+)["']""", re.I)


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.ids = set()
        self.lang = ""
        self.switches = []
        self.redirect = False
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "meta" and a.get("http-equiv", "").lower() == "refresh":
            self.redirect = True
            m = re.search(r"url\s*=\s*(.+)", a.get("content", ""), re.I)
            if m:
                self.refs.append(("redirect", m.group(1).strip("' ")))
        for key in ("href", "src", "poster", "data"):
            if key in a and a[key] is not None and (key != "data" or tag == "object"):
                self.refs.append((tag + "[" + key + "]", a[key]))
        if tag == "a" and a.get("lang") and a.get("href"):
            self.switches.append((a["lang"], a["href"]))
        if tag in ("img", "source") and a.get("srcset") and not a["srcset"].lstrip().startswith("data:"):
            for item in a["srcset"].split(","):
                parts = item.strip().split()
                if parts:
                    self.refs.append(("srcset", parts[0]))


def page_url(path):
    name = path.relative_to(ROOT).as_posix()
    if name == "index.html":
        name = ""
    elif name.endswith("/index.html"):
        name = name[:-len("index.html")]
    return ORIGIN + "/" + name


def resolve(source, raw):
    # External sites, mailto, data URIs, etc. are deliberately not fetched.
    if not raw.strip():
        return None, "", "empty URL"
    try:
        url = urlsplit(urljoin(page_url(source), raw.strip()))
    except ValueError:
        return None, "", "invalid URL"
    if url.scheme not in ("http", "https") or url.netloc.lower() != HOST:
        return None, "", ""
    target = (ROOT / unquote(url.path).lstrip("/")).resolve()
    if not target.is_relative_to(ROOT):
        return None, "", "path outside public/"
    if target.is_dir():
        target = target / "index.html"
    if not target.is_file():
        return None, "", "missing local target"
    return target, unquote(url.fragment), ""


def main():
    pages = {p: Page(p.read_text(encoding="utf-8")) for p in sorted(ROOT.rglob("*.html"))}
    css = sorted(ROOT.rglob("*.css"))
    errors = set()
    counts = Counter()

    def error(source, kind, raw, message):
        errors.add(f"{source.relative_to(ROOT)}: {kind} {raw!r}: {message}")

    def check(source, kind, raw):
        target, fragment, issue = resolve(source, raw)
        if issue:
            error(source, kind, raw, issue)
        elif target:
            counts["local"] += 1
            if fragment and target in pages and not pages[target].redirect:
                if not fragment.startswith(":~:text=") and fragment not in pages[target].ids:
                    error(source, kind, raw, "missing HTML anchor")
        else:
            counts["external_or_other"] += 1
        return target

    for path, page in pages.items():
        for kind, raw in page.refs:
            check(path, kind, raw)
        # Explicit language links must lead to the indicated language.
        # Hugo redirect aliases may have no language switch.
        for lang, raw in page.switches:
            target, _, issue = resolve(path, raw)
            if not issue and target in pages and not pages[target].redirect:
                if pages[target].lang.split("-")[0].lower() != lang.split("-")[0].lower():
                    error(path, "language", raw, f"expected {lang}, got {pages[target].lang}")
        if not page.redirect and path.name != "404.html":
            expected = "en" if path.relative_to(ROOT).parts[0] == "en" else "ja"
            if page.lang.split("-")[0].lower() != expected:
                error(path, "html lang", page.lang, f"expected {expected}")
            langs = {lang.split("-")[0].lower() for lang, _ in page.switches}
            if not {"ja", "en"} <= langs:
                error(path, "language switch", str(sorted(langs)), "missing Japanese or English link")
    for path in css:
        for match in CSS_URL.finditer(re.sub(r"/\*.*?\*/", "", path.read_text(encoding="utf-8"), flags=re.S)):
            check(path, "CSS asset", (match.group(1) or match.group(2)).strip())
    for required in ("index.html", "en/index.html"):
        if ROOT / required not in pages:
            errors.add(f"Required page missing: {required}")
    print(f"Checked {len(pages)} HTML files, {len(css)} CSS files, {counts['local']} local references; {counts['external_or_other']} external/other references not fetched.")
    if errors:
        for item in sorted(errors):
            print(item, file=sys.stderr)
        print(f"Site validation failed: {len(errors)} unique errors.", file=sys.stderr)
        return 1
    print("Site validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
