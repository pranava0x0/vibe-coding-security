#!/usr/bin/env python3
"""
Build the Vibe Coding · Security Issue Tracking static site + LLM-friendly outputs.

Outputs (in dist/):
  Per page:
    - <page>.html (rendered)
    - <page>.md (raw markdown source — Mintlify/Anthropic pattern so LLMs
      and tools can fetch the source without re-parsing HTML)

  Site-wide:
    - style.css, .nojekyll
    - llms.txt (llmstxt.org root index)
    - llms-full.txt (full corpus; advisories + playbooks + prevention)
    - llms-ctx.txt (compact: just alerts + advisory TL;DRs)
    - advisories/llms.txt, playbooks/llms.txt, prevention/llms.txt, etc.
      (per-section indexes for narrowly-scoped LLM consumption)
    - sitemap.xml + robots.txt
    - feed.xml (Atom feed of advisories)
    - advisories.json (structured frontmatter dump)
    - search.json (per-page index for client-side search)
    - advisory-schema.json (JSON Schema for advisory frontmatter — enables
      authoring tools to validate)
    - api/v1/advisories.json (versioned API endpoint)
    - api/v1/index.json (top-level API index)

Per page also includes:
  - Semantic HTML with <article>, <header>, <nav>, <aside>, <main>, <footer>
  - <meta name="description"> derived from frontmatter or first paragraph
  - canonical link, Open Graph, Twitter card
  - JSON-LD (TechArticle / Article + ItemList on index pages)
  - <link rel="alternate"> entries for the .md version + RSS + section indexes
  - Per-page TOC (right rail at >=1200px) auto-generated from h2/h3
  - "View raw markdown" link in the page header

Run locally:
    pip install -r site/requirements.txt
    python site/build.py
    open dist/index.html
"""

from __future__ import annotations

import html
import json
import re
import shutil
from dataclasses import dataclass, field
from datetime import date, timezone
from os.path import relpath as _relpath
from pathlib import Path
from collections.abc import Callable
from typing import Any
from xml.sax.saxutils import escape as xml_escape

import markdown  # type: ignore
from markdown.preprocessors import Preprocessor  # type: ignore
from markdown.treeprocessors import Treeprocessor  # type: ignore
import yaml  # type: ignore


REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"
DIST_DIR = REPO_ROOT / "dist"

SITE_URL = "https://pranava0x0.github.io/vibe-coding-security"
REPO_URL = "https://github.com/pranava0x0/vibe-coding-security"
SITE_NAME = "Vibe Coding - Security Issue Tracking"
SITE_NAME_DISPLAY = "Vibe Coding · Security Issue Tracking"
SITE_TAGLINE = (
    "Living index of supply-chain attacks, malicious MCP servers, and "
    "prompt-injection campaigns relevant to vibe coding."
)

SECTIONS: list[tuple[str, str, str]] = [
    ("advisories", "Advisories", "advisories"),
    ("playbooks", "Playbooks", "playbooks"),
    ("prevention", "Prevention", "prevention"),
    ("sources", "Sources", "sources"),
    ("tools", "Tools", "tools"),
]

TOP_LEVEL_PAGES: list[tuple[str, str]] = [
    ("ALERTS.md", "alerts.html"),
    ("QUICKCHECK.md", "quickcheck.html"),
    ("CONTRIBUTING.md", "contributing.html"),
    ("SECURITY.md", "security.html"),
    ("CHANGELOG.md", "changelog.html"),
    ("BACKLOG.md", "backlog.html"),
    ("ISSUES.md", "issues.html"),
]

# Sidebar lists at most this many pages per section; the section index has the rest.
SIDEBAR_MAX_ITEMS = 15
# Above this many h3s the right-rail TOC lists h2s only (the alerts feed has 500+).
TOC_MAX_H3 = 40

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


@dataclass
class Page:
    source_path: Path
    output_path: Path
    title: str
    frontmatter: dict[str, Any] = field(default_factory=dict)
    body: str = ""
    raw_text: str = ""
    section: str = ""
    is_index: bool = False
    description: str = ""
    rendered_html: str = ""
    toc_html: str = ""
    headings: list[tuple[int, str, str]] = field(default_factory=list)


# ────────────────────────────────────────────────────────────────────────────
# Frontmatter + parsing
# ────────────────────────────────────────────────────────────────────────────

def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        data = {}
    return data, text[match.end():]


def derive_title(frontmatter: dict[str, Any], body: str, source_path: Path) -> str:
    if frontmatter.get("title"):
        return str(frontmatter["title"])
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("# "):
            return s[2:].strip()
    return source_path.stem.replace("-", " ").replace("_", " ").title()


def _leading_blockquote_summary(body: str) -> str | None:
    """First paragraph of a leading `>` blockquote, cleaned — the page's intended
    summary (the llmstxt.org convention; README, ALERTS, and several playbooks
    open with one). Returns None if the body doesn't start with a blockquote, so
    callers fall through to first-paragraph extraction. Prevents a page whose body
    leads with a list (e.g. the README's numbered "How to use") from producing a
    meta/OG description that starts mid-list."""
    lines = body.splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].lstrip().startswith("# "):  # skip a leading h1
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
    buf: list[str] = []
    for line in lines[i:]:
        s = line.strip()
        if s.startswith(">"):
            content = s[1:].strip()
            if not content:  # blank `>` line terminates the first paragraph
                break
            buf.append(content)
        elif buf:
            break
        else:
            return None  # no leading blockquote
    if not buf:
        return None
    text = " ".join(buf)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`]+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > 200:
        text = _truncate_on_word(text, 197)
    return text or None



def _truncate_on_word(text: str, cut: int) -> str:
    """Cut `text` at `cut` chars on a word boundary and append an ellipsis.

    One helper for the four places build.py shortens a label (page
    descriptions at 197, Tier-2 pointer labels at LLMS_TIER2_TITLE_MAX - 1);
    before 2026-10-16 each was its own copy of the same idiom."""
    return text[:cut].rsplit(" ", 1)[0] + "…"

def derive_description(frontmatter: dict[str, Any], body: str) -> str:
    if frontmatter.get("description"):
        return str(frontmatter["description"]).strip()

    # A leading `>` blockquote is the page's hand-written summary — prefer it over
    # scraping the first paragraph (which can land on a list item or code block).
    bq = _leading_blockquote_summary(body)
    if bq:
        return bq

    buf: list[str] = []
    in_para = False
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            if buf:
                break
            continue
        if stripped.startswith(("#", "```", ">", "|", "-", "*", "_", "<")):
            if buf:
                break
            continue
        if stripped.startswith("**TL;DR**") or stripped.lower().startswith("tl;dr"):
            in_para = True
            stripped = re.sub(r"^\*\*TL;DR\*\*\s*", "", stripped)
            stripped = re.sub(r"^tl;dr[:\s]*", "", stripped, flags=re.I)
        buf.append(stripped)
        in_para = True
        if len(" ".join(buf)) > 250:
            break

    desc = " ".join(buf)
    desc = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", desc)
    desc = re.sub(r"[*_`]+", "", desc)
    desc = re.sub(r"\s+", " ", desc).strip()
    if len(desc) > 200:
        desc = _truncate_on_word(desc, 197)
    return desc or SITE_TAGLINE


# ────────────────────────────────────────────────────────────────────────────
# Markdown rendering
# ────────────────────────────────────────────────────────────────────────────

def rewrite_links(
    html_text: str,
    current_relpath: Path | None = None,
    source_to_output: dict[Path, Path] | None = None,
) -> str:
    """Rewrite markdown-style hrefs to their built equivalents."""
    github_blob = f"{REPO_URL}/blob/main"
    src_map = source_to_output or {}

    def make_relative(target_rel: Path) -> str:
        if current_relpath is None:
            return str(target_rel).replace("\\", "/")
        current_out = src_map.get(current_relpath) or Path("index.html")
        base_dir = current_out.parent if str(current_out.parent) != "." else Path(".")
        return _relpath(target_rel, base_dir).replace("\\", "/")

    def replace(match: re.Match[str]) -> str:
        url = match.group(1)
        if url.startswith(("http://", "https://", "mailto:", "#", "data:", "javascript:")):
            return match.group(0)

        anchor = ""
        if "#" in url:
            url, anchor = url.split("#", 1)
            anchor = "#" + anchor

        normalized: str | None = None
        if current_relpath is not None and not url.startswith("/"):
            try:
                base_dir = current_relpath.parent
                resolved = (REPO_ROOT / base_dir / url).resolve()
                normalized = str(resolved.relative_to(REPO_ROOT))
            except (ValueError, OSError):
                normalized = None

        if normalized is not None:
            src_path = Path(normalized)
            if src_path in src_map:
                target = src_map[src_path]
                return f'href="{make_relative(target)}{anchor}"'
            if (REPO_ROOT / src_path).exists():
                return f'href="{github_blob}/{normalized}{anchor}" rel="noopener"'

        if url.endswith("/README.md"):
            url = url[: -len("README.md")] + "index.html"
        elif url == "README.md":
            url = "index.html"
        elif url.endswith(".md"):
            url = url[:-3] + ".html"
        elif url.endswith("/"):
            url = url + "index.html"

        return f'href="{url}{anchor}"'

    return re.sub(r'href="([^"]+)"', replace, html_text)


_SAFE_URL_SCHEMES = {"http", "https", "mailto"}
_URL_ATTRIBUTES = ("href", "src")
_URL_NOISE_RE = re.compile(r"[\x00-\x20]+")
_URL_SCHEME_RE = re.compile(r"^([a-z][a-z0-9+.\-]*):")


def _is_safe_url(url: str) -> bool:
    """True for relative URLs, fragments and the schemes in `_SAFE_URL_SCHEMES`."""
    compact = _URL_NOISE_RE.sub("", html.unescape(url)).lower()
    scheme = _URL_SCHEME_RE.match(compact)
    return scheme is None or scheme.group(1) in _SAFE_URL_SCHEMES


class _InertOutput(Treeprocessor):
    """Remove what Markdown syntax itself can make active.

    A Markdown link may carry any URL scheme, and `attr_list` lets the source
    set any attribute. Drop event handlers, inline styles and other attributes
    that load or send, and point a link or image with an unlisted scheme at
    nothing."""

    def run(self, root):
        for element in root.iter():
            for name in list(element.attrib):
                lowered = name.lower()
                if (lowered.startswith("on") or ":" in lowered
                        or lowered in ("srcdoc", "formaction", "action", "style", "ping", "srcset")):
                    del element.attrib[name]
                elif lowered in _URL_ATTRIBUTES and not _is_safe_url(element.attrib[name]):
                    element.attrib[name] = "#"


_POST_HOSTS = ("x.com", "twitter.com", "bsky.app", "mastodon.social", "threads.net")
_POST_URL_RE = re.compile(r"^https://(?:www\.)?([a-z0-9.-]+)/")


class _PostCards(Treeprocessor):
    """Style a quoted social post as a card, with no third-party script.

    A blockquote whose last paragraph links to a post on X, Bluesky, Mastodon
    or Threads gets `class="post-card"`:

        > Post text, quoted exactly.
        >
        > [@handle on X, 2026-11-16](https://x.com/handle/status/123)
    """

    def run(self, root):
        for quote in root.iter("blockquote"):
            paras = [c for c in quote if c.tag == "p"]
            if not paras:
                continue
            for link in paras[-1].iter("a"):
                host = _POST_URL_RE.match(link.get("href", ""))
                if host and host.group(1).removeprefix("www.") in _POST_HOSTS:
                    quote.set("class", "post-card")
                    break


_COMMENT_LINE_RE = re.compile(r"^ {0,3}<!--.*?-->\s*$")


class _DropCommentLines(Preprocessor):
    """Drop lines that are only an HTML comment.

    Tools mark regions of an advisory with comment lines such as
    `<!-- cve-metrics:start -->`. With raw HTML disabled they would be shown
    as text. A top-level fenced block is already stashed when this runs, and
    a line indented four or more spaces is left alone, so a comment inside
    code is kept."""

    def run(self, lines):
        return [line for line in lines if not _COMMENT_LINE_RE.match(line)]


_FENCE_OPEN_RE = re.compile(r"^ {0,3}(?P<fence>`{3,}|~{3,})(?P<info>[^`\n]*)$")
_FENCE_ATTRS_RE = re.compile(r"^\s*\{(?P<attrs>[^}\n]*)\}\s*$")


class _PlainFenceHeaders(Preprocessor):
    """Reduce a fenced block's `{ ... }` header to its language class.

    `fenced_code` builds its HTML before the element tree exists, so attributes
    in a fence header never reach `_InertOutput`. Only `.language` is kept.
    Lines inside an open fence, and lines indented four or more spaces, are
    code and are left as written."""

    def run(self, lines):
        out = []
        open_fence = ""
        for line in lines:
            match = _FENCE_OPEN_RE.match(line)
            if open_fence:
                closes = (match and not match.group("info").strip()
                          and match.group("fence")[0] == open_fence[0]
                          and len(match.group("fence")) >= len(open_fence))
                if closes:
                    open_fence = ""
            elif match:
                open_fence = match.group("fence")
                attrs = _FENCE_ATTRS_RE.match(match.group("info"))
                if attrs:
                    language = next((token[1:] for token in attrs.group("attrs").split()
                                     if re.fullmatch(r"\.[A-Za-z0-9_+\-]+", token)), "")
                    line = f"{line[:match.start('fence')]}{open_fence}{language}"
            out.append(line)
        return out


def render_markdown(body: str) -> tuple[str, str, list[tuple[int, str, str]]]:
    md = markdown.Markdown(extensions=[
        "fenced_code", "tables", "toc", "sane_lists", "codehilite", "attr_list",
    ], extension_configs={
        "codehilite": {"css_class": "code", "guess_lang": False},
        "toc": {"toc_depth": "2-3", "permalink": False, "anchorlink": False},
    })
    # The sweep writes this Markdown after reading web pages it does not control,
    # and the site has no Content-Security-Policy. Without these two processors a
    # tag written outside a code span is escaped and shown as text, not rendered.
    md.preprocessors.deregister("html_block")
    md.inlinePatterns.deregister("html")
    md.preprocessors.register(_PlainFenceHeaders(md), "plain_fence_headers", 27)
    md.preprocessors.register(_DropCommentLines(md), "drop_comment_lines", 22)
    md.treeprocessors.register(_InertOutput(md), "inert_output", -10)
    md.treeprocessors.register(_PostCards(md), "post_cards", -20)
    html_out = md.convert(body)
    toc_html = md.toc  # type: ignore[attr-defined]
    headings: list[tuple[int, str, str]] = []
    for token in md.toc_tokens:  # type: ignore[attr-defined]
        _walk_toc(token, headings, depth=2)
    return html_out, toc_html, headings


def _walk_toc(token: dict, out: list[tuple[int, str, str]], depth: int) -> None:
    out.append((depth, token["id"], token["name"]))
    for child in token.get("children", []):
        _walk_toc(child, out, depth + 1)


# ────────────────────────────────────────────────────────────────────────────
# HTML helpers
# ────────────────────────────────────────────────────────────────────────────

def severity_badge(sev: str | None) -> str:
    if not sev:
        return ""
    s = html.escape(str(sev).lower())
    return f'<span class="badge badge-sev-{s}" aria-label="Severity {s}">{s}</span>'


def status_badge(status: str | None) -> str:
    if not status:
        return ""
    s = html.escape(str(status).lower())
    return f'<span class="badge badge-status-{s}" aria-label="Status {s}">{s}</span>'


def relative_url(target: Page, current: Page) -> str:
    current_dir = current.output_path.parent if str(current.output_path.parent) != "." else Path(".")
    return _relpath(target.output_path, current_dir).replace("\\", "/")


def build_sidebar(current: Page, all_pages: list[Page]) -> str:
    parts: list[str] = ['<nav class="sidebar-inner" aria-label="Site sections">']

    home = next(p for p in all_pages if p.output_path == Path("index.html"))
    parts.append(_nav_link(home, current, "nav-home", "🏠 Home"))

    alerts = next((p for p in all_pages if p.output_path == Path("alerts.html")), None)
    if alerts:
        parts.append(_nav_link(alerts, current, "nav-alerts", "⚠ Alerts"))

    quick = next((p for p in all_pages if p.output_path == Path("quickcheck.html")), None)
    if quick:
        parts.append(_nav_link(quick, current, "nav-alerts", "✓ Quick check"))

    for slug, label, _ in SECTIONS:
        index_page = next((p for p in all_pages if p.section == slug and p.is_index), None)
        if not index_page:
            continue
        url = relative_url(index_page, current)
        active = current.section == slug
        parts.append('<div class="nav-section">')
        parts.append(
            f'<a href="{url}" class="nav-section-header{" active" if active else ""}">{html.escape(label)}</a>'
        )
        if active:
            items = [p for p in all_pages if p.section == slug and not p.is_index]
            if slug == "advisories":
                items.sort(key=lambda p: str(p.frontmatter.get("date_disclosed", "")), reverse=True)
            else:
                items.sort(key=lambda p: p.title.lower())
            total = len(items)
            if total > SIDEBAR_MAX_ITEMS:
                # Listing every advisory made the sidebar ~85% of each advisory
                # page's bytes. Show the newest ones, keep the current page in
                # view, and link the full index for the rest.
                shown = items[:SIDEBAR_MAX_ITEMS]
                if current.section == slug and not current.is_index and all(
                    p.output_path != current.output_path for p in shown
                ):
                    shown.append(current)
                items = shown
            parts.append('<ul class="nav-section-items">')
            for item in items:
                url2 = relative_url(item, current)
                active2 = current.output_path == item.output_path
                cls = ' class="active"' if active2 else ""
                sev = str(item.frontmatter.get("severity", "")).lower()
                dot = f' <span class="dot dot-{html.escape(sev, quote=True)}" aria-hidden="true"></span>' if sev else ""
                parts.append(
                    f'<li><a href="{url2}"{cls}>{html.escape(item.title)}{dot}</a></li>'
                )
            if total > len(items):
                parts.append(
                    f'<li class="nav-more"><a href="{url}">All {total} {html.escape(label.lower())} →</a></li>'
                )
            parts.append('</ul>')
        parts.append('</div>')

    parts.append('</nav>')
    return "\n".join(parts)


def _nav_link(target: Page, current: Page, cls: str, label: str) -> str:
    url = relative_url(target, current)
    active = current.output_path == target.output_path
    full_cls = cls + (" active" if active else "")
    return f'<a href="{url}" class="{full_cls}">{label}</a>'


def build_meta_bar(page: Page) -> str:
    fm = page.frontmatter
    if not fm or page.section != "advisories" or page.is_index:
        return ""
    parts: list[str] = ['<aside class="meta" aria-label="Advisory metadata">']

    badges: list[str] = []
    if fm.get("severity"):
        badges.append(severity_badge(str(fm["severity"])))
    if fm.get("status"):
        badges.append(status_badge(str(fm["status"])))
    if badges:
        parts.append(f'<div class="meta-badges">{"".join(badges)}</div>')

    rows: list[str] = []
    if fm.get("date_disclosed"):
        d = html.escape(str(fm["date_disclosed"]))
        rows.append(
            f'<div class="meta-row"><span class="meta-label">Disclosed</span>'
            f'<time datetime="{d}">{d}</time></div>'
        )
    if fm.get("last_updated"):
        d = html.escape(str(fm["last_updated"]))
        rows.append(
            f'<div class="meta-row"><span class="meta-label">Updated</span>'
            f'<time datetime="{d}">{d}</time></div>'
        )
    if fm.get("ecosystems"):
        chips = "".join(
            f'<span class="chip chip-eco">{html.escape(str(e))}</span>'
            for e in fm["ecosystems"]
        )
        rows.append(f'<div class="meta-row"><span class="meta-label">Ecosystems</span><span class="chips">{chips}</span></div>')
    # Tools and tags can run to a dozen long chips. Folded, so the TL;DR
    # starts on the first screen of a phone.
    more: list[str] = []
    if fm.get("tools_affected"):
        chips = "".join(
            f'<span class="chip chip-tool">{html.escape(str(t))}</span>'
            for t in fm["tools_affected"]
        )
        more.append(f'<div class="meta-row"><span class="meta-label">Tools</span><span class="chips">{chips}</span></div>')
    if fm.get("tags"):
        chips = "".join(
            f'<span class="chip chip-tag">{html.escape(str(t))}</span>'
            for t in fm["tags"]
        )
        more.append(f'<div class="meta-row"><span class="meta-label">Tags</span><span class="chips">{chips}</span></div>')
    if rows:
        parts.append('<div class="meta-rows">')
        parts.extend(rows)
        parts.append('</div>')
    if more:
        n_tools = len(fm.get("tools_affected") or [])
        n_tags = len(fm.get("tags") or [])
        label = ", ".join(x for x in (
            f"{n_tools} tool{'s' if n_tools != 1 else ''}" if n_tools else "",
            f"{n_tags} tag{'s' if n_tags != 1 else ''}" if n_tags else "",
        ) if x)
        parts.append(f'<details class="meta-more"><summary>Affected tools and tags ({label})</summary>'
                     '<div class="meta-rows">')
        parts.extend(more)
        parts.append('</div></details>')

    parts.append('</aside>')
    return "\n".join(parts)


def build_toc(page: Page) -> str:
    if not page.headings or len(page.headings) < 3:
        return ""
    max_depth = 3
    if sum(1 for depth, _, _ in page.headings if depth == 3) > TOC_MAX_H3:
        max_depth = 2
    parts: list[str] = ['<aside class="toc" aria-label="On this page"><h2 class="toc-title">On this page</h2><ol class="toc-list">']
    for depth, slug, name in page.headings:
        if depth > max_depth:
            continue
        cls = f"toc-d{depth}"
        parts.append(f'<li class="{cls}"><a href="#{html.escape(slug)}">{html.escape(name)}</a></li>')
    parts.append('</ol></aside>')
    return "\n".join(parts)


# ────────────────────────────────────────────────────────────────────────────
# Share links (direct links to alerts, advisories and sections)
# ────────────────────────────────────────────────────────────────────────────

ALERTS_OUTPUT = Path("alerts.html")
_HEADING_RE = re.compile(r'<h([23]) id="([^"]+)">(.*?)</h\1>', re.DOTALL)
_ALERT_BLOCK_RE = re.compile(r'<h3 id="([^"]+)">(.*?)</h3>(.*?)(?=<h[1-3][ >]|\Z)', re.DOTALL)
_ADVISORY_HREF_RE = re.compile(r'href="advisories/([A-Za-z0-9][A-Za-z0-9._-]*)\.html"')
# An alert's own advisory is the "→ [advisories/...]" link that ends the entry;
# the body may cite other advisories first.
_ALERT_ARROW_HREF_RE = re.compile(r'→\s*<a href="advisories/([A-Za-z0-9][A-Za-z0-9._-]*)\.html"')
_INDEX_ROW_LINK_RE = re.compile(r'(<td><a href="([A-Za-z0-9][A-Za-z0-9._-]*\.html)">.*?</a>)', re.DOTALL)


def _share_link(href: str, label: str, text: str, describedby: str = "") -> str:
    # aria-describedby points at the heading, so a screen reader's link list
    # says which section or alert each of the many identical labels belongs to.
    desc = f' aria-describedby="{html.escape(describedby, quote=True)}"' if describedby else ""
    return (f'<a class="share" href="{html.escape(href, quote=True)}" '
            f'aria-label="{html.escape(label, quote=True)}"{desc}>{text}</a>')


_ALERT_DATE_RE = re.compile(r"^\s*(\d{4}-\d{2}(?:-\d{2})?)")


def stable_alert_ids(rendered: str) -> tuple[str, dict[str, str]]:
    """Give each alert h3 the id of the advisory it links to.

    The Markdown `toc` extension slugs the heading text, so an alert's anchor
    changed every time its title was edited. The advisory file stem does not
    change, which makes `alerts.html#<stem>` a link that keeps working.

    Several alerts can follow one advisory (updates). The earliest-dated one
    keeps the plain stem and later ones get `<stem>-<date>`, so adding a new
    update, or moving an entry between tiers, never changes an existing id.
    An alert with no advisory link keeps its text slug. Returns the new HTML
    and a map of old id → new id for the page's heading list."""
    blocks = list(_ALERT_BLOCK_RE.finditer(rendered))
    groups: dict[str, list[tuple[str, int]]] = {}
    for i, m in enumerate(blocks):
        link = _ALERT_ARROW_HREF_RE.search(m.group(3)) or _ADVISORY_HREF_RE.search(m.group(3))
        if link:
            date = _ALERT_DATE_RE.match(m.group(2))
            groups.setdefault(link.group(1), []).append((date.group(1) if date else "", i))

    used: set[str] = set(re.findall(r'\sid="([^"]+)"', rendered))
    assigned: dict[int, str] = {}
    for stem, members in groups.items():
        # Oldest first; same-date ties fall back to bottom-up feed order.
        members.sort(key=lambda dm: (dm[0] or "9999", -dm[1]))
        for rank, (date, i) in enumerate(members):
            base = stem if rank == 0 else f"{stem}-{date or rank + 1}"
            new_id, n = base, 2
            while new_id in used and new_id != blocks[i].group(1):
                new_id = f"{base}-{n}"
                n += 1
            used.discard(blocks[i].group(1))
            used.add(new_id)
            assigned[i] = new_id

    remap: dict[str, str] = {}
    out: list[str] = []
    pos = 0
    for i, m in enumerate(blocks):
        out.append(rendered[pos:m.start()])
        if i in assigned:
            remap[m.group(1)] = assigned[i]
            out.append(f'<h3 id="{assigned[i]}">{m.group(2)}</h3>{m.group(3)}')
        else:
            out.append(m.group(0))
        pos = m.end()
    out.append(rendered[pos:])
    return "".join(out), remap


def add_share_links(rendered: str, page: Page) -> str:
    """Append a share control to every h2/h3 that has an id.

    On the alerts feed each h3 is an alert and gets a visible "Share" pill; on
    other pages a quieter "#" link. On the advisories index, each row's
    advisory link gets one too, so an advisory can be shared from the list
    without opening it first."""
    alerts = page.output_path == ALERTS_OUTPUT

    def heading(match: re.Match[str]) -> str:
        level, hid, inner = match.group(1), match.group(2), match.group(3)
        if alerts and level == "3":
            link = _share_link(f"#{hid}", "Share link to this alert", "Share", hid)
        else:
            link = _share_link(f"#{hid}", "Copy link to this section", "#", hid)
        return f'<h{level} id="{hid}">{inner} {link}</h{level}>'

    out = _HEADING_RE.sub(heading, rendered)
    if page.section == "advisories" and page.is_index:
        # Hook for the stacked-card layout on narrow screens (style.css).
        out = out.replace("<table>", '<table class="adv-index">', 1)
        out = _INDEX_ROW_LINK_RE.sub(
            lambda m: f'{m.group(1)} {_share_link(m.group(2), "Share link to this advisory", "Share")}',
            out,
        )
    return out


HOME_LATEST_N = 5


def build_home_latest(all_pages: list[Page]) -> str:
    """Newest advisories at the top of the home page, one tap from landing."""
    advisories = [p for p in all_pages if p.section == "advisories" and not p.is_index]
    advisories.sort(key=lambda p: str(p.frontmatter.get("date_disclosed", "")), reverse=True)
    items = []
    for p in advisories[:HOME_LATEST_N]:
        sev = html.escape(str(p.frontmatter.get("severity", "")).lower(), quote=True)
        when = html.escape(str(p.frontmatter.get("date_disclosed", "")))
        href = html.escape(p.output_path.as_posix(), quote=True)
        items.append(
            f'<li><a href="{href}">{html.escape(p.title)}</a> '
            f'<span class="latest-meta"><time datetime="{when}">{when}</time>'
            + (f' · <span class="sev-text sev-text-{sev}">{sev}</span>' if sev else "")
            + f' {_share_link(href, "Share link to this advisory", "Share")}</span></li>'
        )
    if not items:
        return ""
    return (
        '<section class="latest" aria-labelledby="latest-advisories">'
        '<h2 id="latest-advisories">Latest advisories</h2>'
        f'<ol class="latest-list">{"".join(items)}</ol>'
        '<p class="latest-more"><a href="alerts.html">All active alerts →</a> · '
        '<a href="advisories/index.html">All advisories →</a></p>'
        '</section>'
    )


def build_breadcrumb(page: Page, all_pages: list[Page]) -> str:
    if not page.section or page.is_index:
        return ""
    home = next(p for p in all_pages if p.output_path == Path("index.html"))
    section_idx = next(
        (p for p in all_pages if p.section == page.section and p.is_index),
        None,
    )
    if not section_idx:
        return ""
    parts = [
        '<nav class="breadcrumb" aria-label="Breadcrumb">',
        f'<a href="{relative_url(home, page)}">Home</a>',
        '<span aria-hidden="true">›</span>',
        f'<a href="{relative_url(section_idx, page)}">{html.escape(section_idx.title)}</a>',
        '</nav>',
    ]
    return "\n".join(parts)


def build_page_actions(page: Page) -> str:
    """'View raw markdown' / 'Edit on GitHub' actions in the page header."""
    md_name = page.output_path.name.replace(".html", ".md")
    md_url = md_name
    try:
        src_rel = page.source_path.relative_to(REPO_ROOT)
        gh_edit = f"{REPO_URL}/blob/main/{src_rel.as_posix()}"
    except ValueError:
        gh_edit = REPO_URL
    return (
        '<div class="page-actions">'
        f'<a href="{html.escape(page.output_path.name)}" class="page-action share">Share</a>'
        f'<a href="{md_url}" class="page-action" rel="alternate">View raw markdown</a>'
        f'<a href="{gh_edit}" class="page-action" rel="noopener">Edit on GitHub ↗</a>'
        '</div>'
    )


# ────────────────────────────────────────────────────────────────────────────
# JSON-LD
# ────────────────────────────────────────────────────────────────────────────

def build_jsonld(page: Page, page_url: str, all_pages: list[Page]) -> str:
    fm = page.frontmatter

    # Advisories index → ItemList
    if page.section == "advisories" and page.is_index:
        items = [p for p in all_pages if p.section == "advisories" and not p.is_index]
        items.sort(key=lambda p: str(p.frontmatter.get("date_disclosed", "")), reverse=True)
        data = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Vibe Coding Security Advisories",
            "url": page_url,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "url": f"{SITE_URL}/{p.output_path.as_posix()}",
                    "name": p.title,
                }
                for i, p in enumerate(items)
            ],
        }
    elif page.section == "advisories" and not page.is_index:
        data = {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": page.title,
            "description": page.description,
            "url": page_url,
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME_DISPLAY, "url": SITE_URL},
            "keywords": ", ".join(list(fm.get("tags", [])) + list(fm.get("ecosystems", []))),
            "articleSection": "Security Advisory",
        }
        if fm.get("date_disclosed"):
            data["datePublished"] = str(fm["date_disclosed"])
        if fm.get("last_updated"):
            data["dateModified"] = str(fm["last_updated"])
    else:
        data = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": page.title,
            "description": page.description,
            "url": page_url,
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME_DISPLAY, "url": SITE_URL},
        }
    # A title holding "</script>" must not end the element, so the three
    # characters HTML gives meaning to are written as JSON escapes.
    payload = json.dumps(data).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return '<script type="application/ld+json">' + payload + "</script>"


# ────────────────────────────────────────────────────────────────────────────
# Page discovery & rendering
# ────────────────────────────────────────────────────────────────────────────

def discover_pages() -> list[Page]:
    pages: list[Page] = []

    readme = REPO_ROOT / "README.md"
    if readme.exists():
        pages.append(Page(source_path=readme, output_path=Path("index.html"), title=SITE_NAME_DISPLAY))

    for src_name, out_name in TOP_LEVEL_PAGES:
        src = REPO_ROOT / src_name
        if not src.exists():
            continue
        pages.append(Page(source_path=src, output_path=Path(out_name), title=src.stem))

    for slug, label, src_dir in SECTIONS:
        sec_dir = REPO_ROOT / src_dir
        if not sec_dir.is_dir():
            continue
        for md_path in sorted(sec_dir.glob("*.md")):
            is_index = md_path.name == "README.md"
            out_name = "index.html" if is_index else f"{md_path.stem}.html"
            pages.append(Page(
                source_path=md_path,
                output_path=Path(slug) / out_name,
                title=md_path.stem,
                section=slug,
                is_index=is_index,
            ))
    return pages


def _strip_leading_h1(body: str) -> str:
    """Remove the first '# Heading' line from a markdown body if present.

    The template renders the title as <h1 class="page-title">, so a body-level
    h1 would produce two h1s on the page (bad for accessibility + SEO)."""
    lines = body.splitlines()
    i = 0
    # skip leading blank lines
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].lstrip().startswith("# "):
        # drop the line + any immediately-following blank
        del lines[i]
        if i < len(lines) and not lines[i].strip():
            del lines[i]
    return "\n".join(lines)


def preprocess(pages: list[Page]) -> None:
    src_map: dict[Path, Path] = {}
    for p in pages:
        try:
            src_map[p.source_path.relative_to(REPO_ROOT)] = p.output_path
        except ValueError:
            pass

    for p in pages:
        text = p.source_path.read_text(encoding="utf-8")
        p.raw_text = text
        fm, body = parse_frontmatter(text)
        p.frontmatter = fm
        p.body = body
        p.title = derive_title(fm, body, p.source_path)
        p.description = derive_description(fm, body)

        # Strip body-level h1 to avoid duplicating the template's h1
        body_for_render = _strip_leading_h1(body)

        rendered, toc, headings = render_markdown(body_for_render)
        try:
            relpath_in_repo = p.source_path.relative_to(REPO_ROOT)
        except ValueError:
            relpath_in_repo = None
        rendered = rewrite_links(rendered, relpath_in_repo, src_map)
        if p.output_path == ALERTS_OUTPUT:
            rendered, remap = stable_alert_ids(rendered)
            headings = [(d, remap.get(s, s), n) for d, s, n in headings]
        p.rendered_html = add_share_links(rendered, p)
        p.toc_html = toc
        p.headings = headings


def render_page(page: Page, all_pages: list[Page], template: str) -> str:
    sidebar = build_sidebar(page, all_pages)
    meta_bar = build_meta_bar(page)
    toc = build_toc(page)
    crumb = build_breadcrumb(page, all_pages)
    actions = build_page_actions(page)

    depth = len(page.output_path.parts) - 1
    asset_prefix = "../" * depth if depth else ""

    page_url = f"{SITE_URL}/{page.output_path.as_posix()}"
    if page.output_path == Path("index.html"):
        page_url = SITE_URL + "/"

    md_alt_url = page_url[:-5] + ".md" if page_url.endswith(".html") else page_url + "index.md"

    jsonld = build_jsonld(page, page_url, all_pages)

    og_type = "article" if page.section == "advisories" and not page.is_index else "website"

    if page.output_path == Path("index.html"):
        html_title = SITE_NAME_DISPLAY
    else:
        html_title = f"{html.escape(page.title)} — {SITE_NAME_DISPLAY}"

    out = template
    repl = {
        "{{TITLE}}": html.escape(page.title),
        "{{HTML_TITLE}}": html_title,
        "{{DESCRIPTION}}": html.escape(page.description),
        "{{CANONICAL}}": html.escape(page_url),
        "{{MD_ALTERNATE}}": html.escape(md_alt_url),
        "{{OG_TYPE}}": og_type,
        "{{ASSET_PREFIX}}": asset_prefix,
        "{{SIDEBAR}}": sidebar,
        "{{BREADCRUMB}}": crumb,
        "{{META}}": meta_bar,
        "{{ACTIONS}}": actions,
        "{{TOC}}": toc,
        "{{CONTENT}}": (build_home_latest(all_pages) if page.output_path == Path("index.html") else "")
        + page.rendered_html,
        "{{BUILD_DATE}}": date.today().isoformat(),
        "{{JSONLD}}": jsonld,
        "{{SITE_URL}}": SITE_URL,
        "{{REPO_URL}}": REPO_URL,
        "{{HAS_TOC}}": "has-toc" if toc else "",
    }
    for k, v in repl.items():
        out = out.replace(k, v)
    return out


# ────────────────────────────────────────────────────────────────────────────
# LLM-friendly outputs
# ────────────────────────────────────────────────────────────────────────────

def _human_size(num_bytes: int) -> str:
    """Approximate human-readable byte size for the llms.txt index.

    Rounded to the nearest 10KB (or 0.1MB) so the figure stays accurate as the
    corpus grows without jittering on every build — keeps determinism intact
    while never going stale the way a hardcoded '~230KB' did."""
    kb = num_bytes / 1024
    if kb < 1000:
        return f"~{round(kb / 10) * 10}KB"
    return f"~{kb / 1024:.1f}MB"


def _page_md_url(p: Page) -> str:
    return f"{SITE_URL}/{p.output_path.as_posix()[:-5]}.md"


def _page_html_url(p: Page) -> str:
    if p.output_path == Path("index.html"):
        return SITE_URL + "/"
    return f"{SITE_URL}/{p.output_path.as_posix()}"


# ─── llms.txt family: count-bounded, not age-bounded ───────────────────────
# 2026-08-06: replaces the per-entry character-trim stopgap (nine tightenings
# between 2026-05-30 and 2026-08-05, interval collapsing from ~3 weeks to ~2
# days) per plans/2026-08-architecture/05-robots-llms-scraping.md §2. That
# trim lowered the slope but the corpus's growth is unbounded, so the files
# kept re-hitting their byte caps. The fix: bound the *count* of full entries,
# not their age or length. Tier 1 = the N most recently updated advisories,
# unioned with every still-active/ongoing incident (a live incident belongs
# in full regardless of recency). Tier 2 = everything else, as a one-line
# pointer. Nothing disappears — every advisory keeps its page, .md mirror,
# advisories.json row, and per-section llms.txt entry; Tier 2 just doesn't
# duplicate the content inline anymore. Output size is now O(1) in corpus
# size — see tests/test_llms.py's budget policy and test_llms_outputs_are_count_bounded.
# These are the "N most recent" component of Tier 1 — actual Tier 1 size is
# this union'd with every status:active/ongoing advisory, which as of
# 2026-08-06 is 58 of 176 advisories on its own (well above the ~34 assumed
# when this scheme was specified) and is the dominant term. Kept modest here
# because the active/ongoing set already provides a large, non-optional floor;
# raising these further mostly adds size without much marginal recency value.
# If the active/ongoing count keeps growing, the fix is triaging stale
# "active" advisories back to patched/historical, not raising these numbers.
LLMS_TXT_TIER1 = 8
LLMS_CTX_TIER1 = 15
LLMS_FULL_TIER1 = 15
# Max characters for a Tier-2 (one-line pointer) title in root llms.txt. Titles
# in this corpus run long (100–200 chars); truncating the *label* to this on a
# word boundary halves the Tier-2 byte slope while keeping every advisory's page
# link intact. Added 2026-09-16 when the Tier-2 floor breached the byte budget;
# the full title still lives in advisories/llms.txt, the page, and advisories.json.
LLMS_TIER2_TITLE_MAX = 72
# Root llms.txt lists only this many Tier-2 (one-line) advisories; the complete
# Tier-2 list lives in advisories/llms.txt, which the root file points at.
# Added 2026-09-20 (BACKLOG "llms.txt Tier-2 floor", option b): Tier 2 was the
# O(n) term no fitter could shrink — ~200 B per advisory, 258 advisories, and
# the file sat 9 bytes under budget after that day's two new entries. llmstxt.org
# intends the root file as an index of indexes, and the per-section index is
# already complete, so the root now carries the newest Tier-2 pointers plus one
# link to the full list. Size is O(1) in corpus size again.
LLMS_TXT_TIER2_RECENT = 40
# llms-ctx.txt lists only this many Tier-2 pointers for the same reason, and
# links the complete advisories/llms.txt for the rest. Added 2026-10-16: the
# ctx file breached its budget at TIER1_FLOOR with 361 untruncated one-liners
# (122,151 of 133,493 B); a label truncation alone would have recurred at
# roughly 650 advisories, which at ~2.6 new files a day is a few months away.
LLMS_CTX_TIER2_RECENT = 60
# llms-full.txt keeps the TL;DR + pointer form for only this many Tier-2
# advisories (newest first) and lists the rest as one line each: full title,
# page URL, .md mirror. Added 2026-10-20: the full file breached its budget
# with Tier 1 already at TIER1_FLOOR, and the measurement was 366 Tier-2
# TL;DR entries at ~1.8 KB each (645 KB of a 1,004 KB file) — the same O(n)
# term the ctx file had on 2026-10-16, one file over. Every advisory keeps its
# title and links here (test_llms_full_contains_every_advisory), so nothing
# becomes unreachable; the freed room lets the fitter grow Tier 1 back above
# the floor instead of shrinking coverage.
LLMS_FULL_TIER2_RECENT = 200

# Byte budgets, and the end of the hand-tuned-knob era.
#
# Tier-1 membership used to be a hardcoded integer a human lowered every time
# a sweep breached a cap: LLMS_TXT_TIER1_MAX went 40 -> 36 -> 34 in nine days
# (2026-08-20/22/29), and before that the per-entry description trim ratcheted
# 90 -> 70 -> 60 -> 52 -> 40 -> 34 -> 30 -> 24 -> 14 chars across eight
# consecutive sweeps. Both knobs were solving for the same thing — "fit the
# byte budget" — by hand, and each adjustment silently reduced how much of the
# corpus the index actually covered.
#
# The budget is the real constraint; membership is just the variable that
# satisfies it. So the build now *solves* for the largest Tier 1 that fits
# (see _fit_tier1_max). Coverage is maximized for whatever budget exists, the
# knob never needs editing again, and a growing active/ongoing set costs
# coverage gradually and visibly instead of via a surprise CI failure.
#
# Caps and headroom live here, and tests/test_llms.py imports them, so the
# build target and the test threshold cannot drift apart. HEADROOM_FRACTION
# keeps a margin below the hard cap: a build that fills its budget exactly is
# still well clear of the number that would break a consumer.
LLMS_TXT_CAP = 80 * 1024
LLMS_CTX_CAP = 152 * 1024
LLMS_FULL_CAP = 1152 * 1024
HEADROOM_FRACTION = 0.15

LLMS_TXT_BUDGET = int(LLMS_TXT_CAP * (1 - HEADROOM_FRACTION))
LLMS_CTX_BUDGET = int(LLMS_CTX_CAP * (1 - HEADROOM_FRACTION))
LLMS_FULL_BUDGET = int(LLMS_FULL_CAP * (1 - HEADROOM_FRACTION))

# Floor on Tier-1 membership: below this the file stops being useful as an
# index at all. If a render at the floor still exceeds budget, the build emits
# it anyway and the test cap fails loudly — that is a real signal (the
# active/ongoing set needs a triage pass), not something to paper over.
TIER1_FLOOR = 8


def _sorted_by_recency(advisories: list[Page]) -> list[Page]:
    """Most-recently-updated first — matches build_atom_feed's sort key."""
    return sorted(
        advisories,
        key=lambda p: str(p.frontmatter.get("last_updated") or p.frontmatter.get("date_disclosed") or ""),
        reverse=True,
    )


def _split_tiers(
    advisories: list[Page], tier1_n: int, tier1_max: int | None = None
) -> tuple[list[Page], list[Page]]:
    """Split into Tier 1 (full detail) and Tier 2 (one-line pointer).

    Tier 1 = the `tier1_n` most recently updated advisories, unioned with
    every advisory whose status is still active/ongoing. Both tiers preserve
    recency order. This is the one control surface for output size — lower
    `tier1_n` if a budget is breached, don't raise the byte cap.

    `tier1_max` hard-caps Tier 1 membership, keeping the most recent and
    demoting the rest to Tier 2 (they stay listed, just as one-liners).
    Added 2026-08-20: the active/ongoing union has no upper bound (65 of 197
    advisories today), so it grew past every fixed entry count and the
    per-entry description trim had been cut to 14 chars over six consecutive
    sweeps without stopping the recurrence. Capping membership bounds the
    file in corpus size as originally intended, without misreporting any
    advisory's status to fit a budget."""
    ordered = _sorted_by_recency(advisories)
    recent_ids = {id(p) for p in ordered[:tier1_n]}
    tier1_ids = {
        id(p) for p in ordered
        if id(p) in recent_ids or p.frontmatter.get("status") in ("active", "ongoing")
    }
    tier1 = [p for p in ordered if id(p) in tier1_ids]
    if tier1_max is not None and len(tier1) > tier1_max:
        keep = {id(p) for p in tier1[:tier1_max]}
        tier1 = [p for p in tier1 if id(p) in keep]
        tier1_ids = keep
    tier2 = [p for p in ordered if id(p) not in tier1_ids]
    return tier1, tier2


def _fit_tier1_max(render: Callable[[int], str], hi: int, budget: int) -> str:
    """Render at the largest Tier-1 membership that fits `budget` bytes.

    Output size grows monotonically with Tier-1 membership (promoting an
    advisory from a one-line pointer to full detail can only add bytes), so a
    binary search finds the maximum in O(log n) renders and is fully
    deterministic — same corpus in, same bytes out, which test_build_is_deterministic
    depends on.

    Replaces the manual LLMS_*_TIER1_MAX constants; see the budget block above
    for why. If even TIER1_FLOOR doesn't fit, the floor render is returned so
    the byte-cap test fails visibly rather than the index silently shrinking
    to nothing."""
    floor_render = render(TIER1_FLOOR)
    if len(floor_render.encode("utf-8")) > budget:
        return floor_render
    best = floor_render
    lo, high = TIER1_FLOOR, max(TIER1_FLOOR, hi)
    while lo < high:
        mid = (lo + high + 1) // 2
        candidate = render(mid)
        if len(candidate.encode("utf-8")) <= budget:
            lo, best = mid, candidate
        else:
            high = mid - 1
    return best


def _tier2_pointer_lines(tier2: list[Page], recent_n: int) -> list[str]:
    """One-line pointers for the `recent_n` newest Tier-2 advisories, then one
    line linking advisories/llms.txt, which is complete by construction.

    Shared by root llms.txt (bounded 2026-09-20) and llms-ctx.txt (bounded
    2026-10-16) so the two files cannot drift. The index link is emitted
    whether or not anything was left over: the files' headers promise it, and
    tests/test_llms.py asserts it, independent of the corpus size."""
    out: list[str] = []
    shown, rest = tier2[:recent_n], tier2[recent_n:]
    for p in shown:
        label = p.title
        if len(label) > LLMS_TIER2_TITLE_MAX:
            label = _truncate_on_word(label, LLMS_TIER2_TITLE_MAX - 1)
        out.append(f"- [{label}]({_page_html_url(p)})")
    index_link = f"[advisories/llms.txt]({SITE_URL}/advisories/llms.txt)"
    if rest:
        out.append(
            f"- …and {len(rest)} older advisories, every one listed with its full title in {index_link}"
        )
    else:
        out.append(f"- The complete list, every title in full, is {index_link}")
    return out


def _advisory_pages(pages: list[Page]) -> list[Page]:
    return [p for p in pages if p.section == "advisories" and not p.is_index]


def _natural_tier1_size(pages: list[Page], tier1_n: int) -> int:
    """Tier-1 membership the tier rule asks for, before any budget trimming.

    This is the upper bound handed to _fit_tier1_max, so a file renders exactly
    as the rule specifies and is trimmed *only* when that would breach budget.
    Passing the whole corpus instead would let a file inflate past its own
    definition just because budget was available — which matters for
    llms-ctx.txt, whose entire purpose is being compact."""
    tier1, _ = _split_tiers(_advisory_pages(pages), tier1_n)
    return len(tier1)


def build_llms_txt(pages: list[Page], full_bytes: int | None = None, ctx_bytes: int | None = None) -> str:
    return _fit_tier1_max(
        lambda n: _render_llms_txt(pages, full_bytes, ctx_bytes, n),
        hi=_natural_tier1_size(pages, LLMS_TXT_TIER1),
        budget=LLMS_TXT_BUDGET,
    )


def _render_llms_txt(
    pages: list[Page], full_bytes: int | None, ctx_bytes: int | None, tier1_max: int
) -> str:
    lines: list[str] = [
        f"# {SITE_NAME}",
        "",
        f"> {SITE_TAGLINE}",
        "",
        "Tracks active supply-chain attacks (npm + PyPI), malicious MCP servers, ",
        "CVEs in AI coding tools (Cursor, Claude Code, Windsurf, Gemini CLI, Copilot), ",
        "prompt-injection campaigns, and credential-theft incidents that target ",
        "people who build with AI coding tools. Every advisory has concrete ",
        "'am I affected?' commands, IOCs where available, and links to recovery playbooks.",
        "",
        "Audience: solo devs and small teams shipping with Cursor, Claude Code, ",
        "Lovable, v0, Bolt, Replit, Windsurf, Codex.",
        "",
        "Every page is also available as raw markdown (replace `.html` with `.md` ",
        "in any URL, or follow the `<link rel=\"alternate\">` declaration).",
        "",
        "## Active alerts",
        "",
        f"- [Alerts feed]({SITE_URL}/alerts.html) ([md]({SITE_URL}/alerts.md)): single scannable feed of active, recent, and historical incidents",
        f"- [Atom feed]({SITE_URL}/feed.xml): subscribe for new advisories in any RSS reader",
        "",
    ]

    advisories = _advisory_pages(pages)
    tier1, tier2 = _split_tiers(advisories, LLMS_TXT_TIER1, tier1_max)

    lines.append("## Advisories")
    lines.append("")
    lines.append(
        f"Full detail below for the {len(tier1)} most recently updated advisories plus "
        "every still-active/ongoing incident. Older, resolved advisories are listed as "
        "one-line pointers in 'More advisories' — each still has its own full page, "
        "`.md` mirror, and `advisories.json` row; nothing is dropped, just not inlined here."
    )
    lines.append("")
    for p in tier1:
        sev = p.frontmatter.get("severity", "")
        date_d = p.frontmatter.get("date_disclosed", "")
        meta = f" [{sev}]" if sev else ""
        meta += f" {date_d}" if date_d else ""
        # Tier 1 is count-bounded (LLMS_TXT_TIER1 recent ∪ all active/ongoing),
        # not corpus-size-bounded — but the active/ongoing set itself has no
        # upper bound (62 of 193 advisories as of 2026-08-13, up from 62 of 190
        # on 2026-08-11), so Tier 1 can still grow past a fixed entry count.
        # This trim keeps per-entry size small enough that Tier 1's total
        # stays in budget even as the active count grows; tightened 90->70
        # chars 2026-08-11, then 70->60 chars 2026-08-13, then 60->52 chars
        # 2026-08-14, then 52->40->34 chars 2026-08-16 when 64 active/ongoing
        # advisories (up from 62 on 2026-08-13) exhausted the prior margin
        # again, then 34->30 chars 2026-08-17 when one more new advisory
        # exhausted it again. If this keeps recurring, the active/ongoing
        # count itself needs a triage pass (many are plausibly stale) —
        # see BACKLOG.md.
        # then 30->24 chars 2026-08-18 when the new MLflow advisory
        # exhausted it again, then 24->14 chars 2026-08-19 when two new
        # advisories (CoSnitch, NullReceiver) plus the better-auth/NextAuth
        # updates exhausted it again. Cutting deeper this time for margin.
        # Restored 14->36 chars 2026-08-20: with LLMS_TXT_TIER1_MAX capping
        # membership, this file no longer grows with the active/ongoing count,
        # so the description no longer has to be trimmed to unreadability.
        # 36 (not 60) keeps ~3KB of budget margin for future sweeps.
        desc = p.description
        if len(desc) > 36:
            desc = _truncate_on_word(desc, 35)
        lines.append(
            f"- [{p.title}]({_page_html_url(p)}) ([md]({_page_md_url(p)})){meta}: {desc}"
        )
    lines.append("")

    if tier2:
        lines.append("### More advisories (older, resolved — one line each)")
        lines.append("")
        # 2026-09-10: Tier 2 is the O(n) term, and it is the one the fitter
        # cannot shrink. At TIER1_FLOOR this file is ~8 full entries plus one
        # line per remaining advisory, so a Tier-2 line is bounded below by its
        # label + absolute URL. On 2026-09-10 the " — severity — date" suffix
        # was dropped (~5 KB); on 2026-09-16 the floor breached again by ~950 B
        # as three new advisories landed (BACKLOG "llms.txt Tier-2 floor" came
        # due, as the 2026-09-15 run predicted). Fix applied: the Tier-2 label
        # is truncated to LLMS_TIER2_TITLE_MAX chars on a word boundary. Every
        # advisory still appears with its own page link — the completeness
        # contract in tests/test_llms.py now checks that page link (the stable
        # identifier) rather than the full prose title, since a truncated title
        # is a cosmetic label while the link is what makes the entry complete.
        # This halves the Tier-2 slope without dropping any advisory. The full
        # untruncated title still lives in the per-section advisories/llms.txt,
        # on the advisory's own page, and in advisories.json.
        # 2026-09-20: Tier 2 is now bounded too. The root file lists the
        # LLMS_TXT_TIER2_RECENT newest Tier-2 pointers and links the complete
        # per-section index for the rest; the completeness contract in
        # tests/test_llms.py checks advisories/llms.txt (complete by
        # construction) and that the root links to it.
        lines.extend(_tier2_pointer_lines(tier2, LLMS_TXT_TIER2_RECENT))
        lines.append("")

    for slug, label, _ in SECTIONS:
        if slug == "advisories":
            continue
        items = [p for p in pages if p.section == slug and not p.is_index]
        items.sort(key=lambda p: p.title.lower())
        if not items:
            continue
        lines.append(f"## {label}")
        lines.append("")
        for p in items:
            lines.append(f"- [{p.title}]({_page_html_url(p)}) ([md]({_page_md_url(p)})): {p.description}")
        lines.append("")

    full_size = _human_size(full_bytes) if full_bytes else "~500KB"
    ctx_size = _human_size(ctx_bytes) if ctx_bytes else "~70KB"
    lines.append("## Optional")
    lines.append("")
    lines.append(f"- [llms-full.txt]({SITE_URL}/llms-full.txt): every advisory + playbook + prevention doc concatenated ({full_size}) for full-context ingestion")
    lines.append(f"- [llms-ctx.txt]({SITE_URL}/llms-ctx.txt): compact context — alerts + per-advisory TL;DRs only ({ctx_size})")
    lines.append(f"- [advisories/llms.txt]({SITE_URL}/advisories/llms.txt): advisories-only index")
    lines.append(f"- [playbooks/llms.txt]({SITE_URL}/playbooks/llms.txt): playbooks-only index")
    lines.append(f"- [prevention/llms.txt]({SITE_URL}/prevention/llms.txt): prevention-only index")
    lines.append(f"- [advisories.json]({SITE_URL}/advisories.json): structured advisory index with frontmatter")
    lines.append(f"- [api/v1/advisories.json]({SITE_URL}/api/v1/advisories.json): same data behind a stable versioned URL")
    lines.append(f"- [advisory-schema.json]({SITE_URL}/advisory-schema.json): JSON Schema for advisory frontmatter")
    lines.append(f"- [GitHub source]({REPO_URL}): raw markdown, contribution guide, issue templates")
    lines.append("")

    return "\n".join(lines)


def build_section_llms_txt(section_slug: str, section_label: str, pages: list[Page]) -> str:
    """Per-section llms.txt — same format as root, scoped to one section."""
    items = [p for p in pages if p.section == section_slug and not p.is_index]
    if section_slug == "advisories":
        items.sort(key=lambda p: str(p.frontmatter.get("date_disclosed", "")), reverse=True)
    else:
        items.sort(key=lambda p: p.title.lower())

    lines: list[str] = [
        f"# {SITE_NAME} — {section_label}",
        "",
        f"> {section_label} section of {SITE_NAME}. {len(items)} entries.",
        "",
        f"Root: {SITE_URL}/llms.txt",
        "",
        f"## {section_label}",
        "",
    ]
    for p in items:
        meta = ""
        if section_slug == "advisories":
            sev = p.frontmatter.get("severity", "")
            date_d = p.frontmatter.get("date_disclosed", "")
            meta = f" [{sev}]" if sev else ""
            meta += f" {date_d}" if date_d else ""
        lines.append(
            f"- [{p.title}]({_page_html_url(p)}) ([md]({_page_md_url(p)})){meta}: {p.description}"
        )
    lines.append("")
    return "\n".join(lines)


def build_llms_full_txt(pages: list[Page]) -> str:
    return _fit_tier1_max(
        lambda n: _render_llms_full_txt(pages, n),
        hi=_natural_tier1_size(pages, LLMS_FULL_TIER1),
        budget=LLMS_FULL_BUDGET,
    )


def _render_llms_full_txt(pages: list[Page], tier1_max: int) -> str:
    advisories = _advisory_pages(pages)
    tier1, tier2 = _split_tiers(advisories, LLMS_FULL_TIER1, tier1_max)
    # Tier 2 keeps recency order from _split_tiers: the newest
    # LLMS_FULL_TIER2_RECENT keep a TL;DR, the rest are one line each.
    tier2_ids = {id(p) for p in tier2[:LLMS_FULL_TIER2_RECENT]}
    tier2_line_ids = {id(p) for p in tier2[LLMS_FULL_TIER2_RECENT:]}

    out: list[str] = [
        f"# {SITE_NAME} — full corpus",
        "",
        f"Generated {date.today().isoformat()} from {REPO_URL}",
        "",
        f"Every playbook, prevention guide, and source list concatenated for LLM ingestion, plus ",
        f"the {len(tier1)} most recently updated advisories (and every still-active/ongoing one) ",
        f"in full. The next {LLMS_FULL_TIER2_RECENT} older, resolved advisories appear as a title + link + TL;DR ",
        f"pointer instead of their full body, and the rest as one line each (title, page, `.md` mirror) — ",
        f"each still has its own full page and `.md` mirror, one click away. ",
        f"The canonical web version of each document is linked above its content.",
        "",
        "---",
        "",
    ]

    def emit(group_label: str, group_pages: list[Page]) -> None:
        out.append(f"# {group_label}")
        out.append("")
        for p in group_pages:
            if p.section == "advisories" and id(p) in tier2_line_ids:
                # One-line Tier 2 (2026-10-20): title + links only. See
                # LLMS_FULL_TIER2_RECENT for why the TL;DR form is bounded.
                out.append(f"- {p.title} — {_page_html_url(p)} ({_page_md_url(p)})")
                continue
            out.append(f"---")
            out.append("")
            out.append(f"<!-- source: {p.source_path.relative_to(REPO_ROOT)} -->")
            out.append(f"<!-- canonical: {_page_html_url(p)} -->")
            out.append("")
            # Prefix with the title as a heading so LLMs can navigate the
            # document by section title. (Bodies typically start with ## TL;DR
            # — without the title, structure is hard to follow.)
            out.append(f"## {p.title}")
            out.append("")
            # Count-bounded Tier 2 (2026-08-06): older/resolved advisories not
            # in Tier 1 get a TL;DR + pointer instead of the full body — see
            # the count-bounded rationale above build_llms_txt. This supersedes
            # the earlier age-based historical/patched trim (2026-07-14
            # through 07-29), which lowered growth's slope but not its sign.
            if p.section == "advisories" and id(p) in tier2_ids:
                tldr = _extract_section(p.body, "TL;DR") or p.description
                out.append((tldr or "").strip())
                out.append("")
                out.append(f"_Full write-up (older/resolved, not inlined here) at {_page_html_url(p)} or {_page_md_url(p)}._")
                out.append("")
            else:
                # Strip the body's own leading # heading if present, to avoid
                # duplication with the prefix above.
                out.append(_strip_leading_h1(p.body).strip())
                out.append("")
        out.append("")

    emit("Advisories", tier1 + tier2)

    playbooks = [p for p in pages if p.section == "playbooks" and not p.is_index]
    playbooks.sort(key=lambda p: p.title.lower())
    emit("Playbooks", playbooks)

    prevention = [p for p in pages if p.section == "prevention" and not p.is_index]
    prevention.sort(key=lambda p: p.title.lower())
    emit("Prevention", prevention)

    sources_pages = [p for p in pages if p.section == "sources" and not p.is_index]
    sources_pages.sort(key=lambda p: p.title.lower())
    emit("Sources", sources_pages)

    tools_pages = [p for p in pages if p.section == "tools"]
    tools_pages.sort(key=lambda p: p.title.lower())
    if tools_pages:
        emit("Tools", tools_pages)

    return "\n".join(out)


def build_llms_ctx_txt(pages: list[Page]) -> str:
    """Compact mid-tier: per-advisory TL;DR + 'am I affected?' in full for the
    LLMS_CTX_TIER1 most recently updated + all active/ongoing advisories; older,
    LLMS_CTX_TIER2_RECENT newest resolved advisories get a one-line pointer
    (label truncated to LLMS_TIER2_TITLE_MAX) and the rest one link to the
    complete advisories/llms.txt — see the Tier-2 comment in
    _render_llms_ctx_txt.

    Tier-1 membership is solved for against LLMS_CTX_BUDGET rather than fixed
    (see the budget block above) — this file had no membership cap at all and
    was at 71% of its test cap, i.e. next in line for the same manual ratchet
    llms.txt and llms-full.txt each went through.

    Pattern documented in: Mintlify's llms.txt guidance + Anthropic docs."""
    return _fit_tier1_max(
        lambda n: _render_llms_ctx_txt(pages, n),
        hi=_natural_tier1_size(pages, LLMS_CTX_TIER1),
        budget=LLMS_CTX_BUDGET,
    )


def _render_llms_ctx_txt(pages: list[Page], tier1_max: int) -> str:
    advisories = _advisory_pages(pages)
    tier1, tier2 = _split_tiers(advisories, LLMS_CTX_TIER1, tier1_max)

    lines: list[str] = [
        f"# {SITE_NAME} — compact context",
        "",
        f"> {SITE_TAGLINE}",
        "",
        f"Generated {date.today().isoformat()}. Compact variant: alerts + per-advisory ",
        "TL;DR + 'am I affected?' commands, in full for the most recently updated and ",
        "still-active/ongoing advisories. The newest older, resolved advisories are ",
        "listed as one-line pointers at the end; the complete list is advisories/llms.txt, ",
        "and llms-full.txt or the advisory's own page has their full content.",
        "",
        f"Index: {SITE_URL}/llms.txt | Full: {SITE_URL}/llms-full.txt | Web: {SITE_URL}/",
        "",
        "---",
        "",
    ]

    for p in tier1:
        sev = p.frontmatter.get("severity", "")
        status = p.frontmatter.get("status", "")
        date_d = p.frontmatter.get("date_disclosed", "")
        tag_line = " | ".join(
            x for x in [
                f"severity={sev}" if sev else "",
                f"status={status}" if status else "",
                f"disclosed={date_d}" if date_d else "",
            ] if x
        )

        # Tier 1 is count-bounded (LLMS_CTX_TIER1), not corpus-size-bounded —
        # this trim exists for readability, not to fight a growing byte cap.
        tldr = _extract_section(p.body, "TL;DR") or p.description
        tldr = tldr.strip()
        tldr_short = tldr[:500] + "…" if len(tldr) > 500 else tldr
        affected = _extract_section(p.body, "Am I affected?")
        affected_short = affected[:400] + "…" if affected and len(affected) > 400 else affected

        lines.append(f"## {p.title}")
        lines.append("")
        if tag_line:
            lines.append(f"_{tag_line}_")
            lines.append("")
        lines.append(f"URL: {_page_html_url(p)}")
        lines.append("")
        lines.append(tldr_short)
        lines.append("")
        if affected_short:
            lines.append("**Am I affected?**")
            lines.append("")
            lines.append(affected_short.strip())
            lines.append("")
        lines.append("---")
        lines.append("")

    if tier2:
        lines.append("## More advisories (older, resolved — one line each)")
        lines.append("")
        # 2026-10-16: Tier 2 was this file's O(n) term too. At TIER1_FLOOR the
        # render was 133,493 B against a 132,300 B budget, and 122,151 B of
        # that was 361 one-liners at a mean of 345 B each (full title, absolute
        # URL, " — severity — date"). The fitter cannot shrink a term that does
        # not depend on Tier-1 membership, so the floor breached and the cap
        # test fired, as the TIER1_FLOOR comment says it should. Same fix as
        # root llms.txt took on 2026-09-20: the LLMS_CTX_TIER2_RECENT newest
        # pointers, label truncated to LLMS_TIER2_TITLE_MAX, plus one link to
        # advisories/llms.txt, which is complete by construction and is where
        # tests/test_llms.py checks completeness. Size is O(1) in corpus size.
        lines.extend(_tier2_pointer_lines(tier2, LLMS_CTX_TIER2_RECENT))
        lines.append("")

    return "\n".join(lines)


def _extract_section(body: str, section_title: str) -> str | None:
    """Return the body of `## <section_title>` until the next `## ` heading."""
    pattern = re.compile(
        rf"^##\s+{re.escape(section_title)}\s*$(.*?)(?=^##\s|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(body)
    if not m:
        return None
    return m.group(1).strip()


def build_sitemap(pages: list[Page]) -> str:
    today = date.today().isoformat()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in pages:
        loc = _page_html_url(p)
        lastmod = str(p.frontmatter.get("last_updated") or today)

        # Frequency + priority hints for crawlers
        if p.output_path == Path("alerts.html") or p.output_path == Path("index.html"):
            changefreq = "daily"
            priority = "1.0"
        elif p.section == "advisories" and not p.is_index:
            changefreq = "monthly"
            priority = "0.8"
        elif p.section == "advisories" and p.is_index:
            changefreq = "weekly"
            priority = "0.9"
        elif p.section in {"playbooks", "prevention"}:
            changefreq = "monthly"
            priority = "0.7"
        else:
            changefreq = "monthly"
            priority = "0.5"

        lines.append("  <url>")
        lines.append(f"    <loc>{html.escape(loc)}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{changefreq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append('</urlset>')
    return "\n".join(lines)


def build_robots() -> str:
    return (
        "# Crawlers welcome. AI/LLM training: explicitly allowed.\n"
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )


def build_atom_feed(pages: list[Page]) -> str:
    advisories = [p for p in pages if p.section == "advisories" and not p.is_index]
    advisories.sort(key=lambda p: str(p.frontmatter.get("last_updated") or p.frontmatter.get("date_disclosed") or ""), reverse=True)

    # Determinism: use the most-recent advisory's last_updated as the feed
    # <updated>, not datetime.now(). This way two consecutive builds produce
    # identical output (only changes when source changes).
    feed_updated_date = (
        str(advisories[0].frontmatter.get("last_updated"))
        if advisories else date.today().isoformat()
    )
    feed_updated = (
        f"{feed_updated_date}T00:00:00Z" if len(feed_updated_date) == 10 else feed_updated_date
    )

    out: list[str] = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom">',
        f'  <title>{xml_escape(SITE_NAME_DISPLAY)}</title>',
        f'  <link href="{SITE_URL}/" rel="alternate"/>',
        f'  <link href="{SITE_URL}/feed.xml" rel="self"/>',
        f'  <id>{SITE_URL}/</id>',
        f'  <updated>{feed_updated}</updated>',
        f'  <subtitle>{xml_escape(SITE_TAGLINE)}</subtitle>',
        '  <generator>vibe-coding-security site builder</generator>',
    ]
    for p in advisories[:25]:
        url = _page_html_url(p)
        updated = str(p.frontmatter.get("last_updated") or p.frontmatter.get("date_disclosed") or feed_updated_date)
        if len(updated) == 10:
            updated = f"{updated}T00:00:00Z"
        out.append("  <entry>")
        out.append(f"    <title>{xml_escape(p.title)}</title>")
        out.append(f'    <link href="{url}"/>')
        out.append(f"    <id>{url}</id>")
        out.append(f"    <updated>{updated}</updated>")
        out.append(f"    <summary>{xml_escape(p.description)}</summary>")
        for tag in p.frontmatter.get("tags", []):
            out.append(f'    <category term="{xml_escape(str(tag), {'"': "&quot;"})}"/>')
        out.append("  </entry>")
    out.append('</feed>')
    return "\n".join(out)


def build_search_index(pages: list[Page]) -> str:
    items = []
    for p in pages:
        url = f"/{p.output_path.as_posix()}"
        items.append({
            "title": p.title,
            "url": url,
            "section": p.section or "root",
            "description": p.description,
            "severity": p.frontmatter.get("severity", ""),
            "status": p.frontmatter.get("status", ""),
            "date_disclosed": str(p.frontmatter.get("date_disclosed", "")),
        })
    return json.dumps({"generated": date.today().isoformat(), "items": items}, indent=2)


def build_advisories_json(pages: list[Page]) -> str:
    data = []
    for p in pages:
        if p.section == "advisories" and not p.is_index:
            data.append({
                "id": p.frontmatter.get("id"),
                "title": p.title,
                "description": p.description,
                "severity": p.frontmatter.get("severity"),
                "status": p.frontmatter.get("status"),
                "date_disclosed": str(p.frontmatter.get("date_disclosed", "")),
                "last_updated": str(p.frontmatter.get("last_updated", "")),
                "ecosystems": p.frontmatter.get("ecosystems", []),
                "tools_affected": p.frontmatter.get("tools_affected", []),
                "tags": p.frontmatter.get("tags", []),
                "url": _page_html_url(p),
                "markdown_url": _page_md_url(p),
                **({"kind": k} if (k := p.frontmatter.get("kind")) else {}),
            })
    data.sort(key=lambda x: str(x.get("date_disclosed") or ""), reverse=True)
    return json.dumps({"generated": date.today().isoformat(), "advisories": data}, indent=2)


def build_advisory_schema() -> str:
    """JSON Schema (draft 2020-12) for advisory frontmatter."""
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": f"{SITE_URL}/advisory-schema.json",
        "title": "VibeCodingSecurityAdvisory",
        "description": "Frontmatter schema for an advisory under advisories/",
        "type": "object",
        "required": ["id", "title", "severity", "status", "date_disclosed", "last_updated"],
        "additionalProperties": True,
        "properties": {
            "id": {
                "type": "string",
                "pattern": "^[0-9]{4}-[0-9]{2}(-[a-z0-9-]+)?$|^ongoing-[a-z0-9-]+$",
                "description": "YYYY-MM-short-id or ongoing-short-id."
            },
            "title": {"type": "string", "minLength": 1, "maxLength": 200},
            "severity": {"enum": ["critical", "high", "medium", "low"]},
            "status": {"enum": ["active", "contained", "patched", "mitigated", "ongoing", "historical", "unconfirmed"]},
            "date_disclosed": {
                "type": "string",
                "pattern": "^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$",
                "description": "Date or partial date — YYYY, YYYY-MM, or YYYY-MM-DD."
            },
            "last_updated": {"type": "string", "format": "date"},
            "ecosystems": {"type": "array", "items": {"type": "string"}},
            "tools_affected": {"type": "array", "items": {"type": "string"}},
            "tags": {"type": "array", "items": {"type": "string"}},
            "kind": {
                "enum": ["malicious-artifact"],
                "description": "malicious-artifact: a package, extension, MCP server, skill or repository not to install."
            },
            "description": {"type": "string"},
        },
    }
    return json.dumps(schema, indent=2)


def build_api_index() -> str:
    return json.dumps({
        "name": SITE_NAME,
        "version": "v1",
        "generated": date.today().isoformat(),
        "endpoints": {
            "advisories": f"{SITE_URL}/api/v1/advisories.json",
            "schema": f"{SITE_URL}/advisory-schema.json",
            "feed": f"{SITE_URL}/feed.xml",
            "sitemap": f"{SITE_URL}/sitemap.xml",
            "llms_index": f"{SITE_URL}/llms.txt",
            "llms_full": f"{SITE_URL}/llms-full.txt",
            "llms_compact": f"{SITE_URL}/llms-ctx.txt",
        },
        "docs": SITE_URL + "/",
        "source": REPO_URL,
        "license": "CC0-1.0",
    }, indent=2)


# ────────────────────────────────────────────────────────────────────────────
# Main
# ────────────────────────────────────────────────────────────────────────────

def main() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True)

    template = (SITE_DIR / "template.html").read_text(encoding="utf-8")

    css = SITE_DIR / "style.css"
    if css.exists():
        shutil.copy(css, DIST_DIR / "style.css")

    # Copy .well-known/ verbatim (security.txt etc.)
    wellknown_src = REPO_ROOT / ".well-known"
    if wellknown_src.is_dir():
        shutil.copytree(wellknown_src, DIST_DIR / ".well-known")

    # Public registry evidence, linked from sources pages. Copy the JSON and its terms notice only.
    evidence_src = REPO_ROOT / "sources" / "cve-evidence"
    for snapshot in [*evidence_src.glob("*.json"), *evidence_src.glob("NOTICE.txt")]:
        target = DIST_DIR / "sources" / "cve-evidence" / snapshot.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(snapshot, target)

    (DIST_DIR / ".nojekyll").touch()

    pages = discover_pages()
    preprocess(pages)

    # HTML pages + .md mirrors
    for page in pages:
        # HTML
        html_path = DIST_DIR / page.output_path
        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(render_page(page, pages, template), encoding="utf-8")

        # Raw markdown mirror (frontmatter preserved if present)
        md_relpath = Path(str(page.output_path).replace(".html", ".md"))
        md_path = DIST_DIR / md_relpath
        md_path.write_text(page.raw_text, encoding="utf-8")

    # Site-wide LLM-friendly outputs. Build full + ctx first so the llms.txt
    # index can report their real byte sizes (keeps the "(~NKB)" annotations
    # honest as the corpus grows, instead of a hardcoded number that goes stale).
    llms_full = build_llms_full_txt(pages)
    llms_ctx = build_llms_ctx_txt(pages)
    (DIST_DIR / "llms.txt").write_text(
        build_llms_txt(pages, len(llms_full.encode("utf-8")), len(llms_ctx.encode("utf-8"))),
        encoding="utf-8",
    )
    (DIST_DIR / "llms-full.txt").write_text(llms_full, encoding="utf-8")
    (DIST_DIR / "llms-ctx.txt").write_text(llms_ctx, encoding="utf-8")

    # Per-section llms.txt
    for slug, label, _ in SECTIONS:
        section_pages = [p for p in pages if p.section == slug]
        if not section_pages:
            continue
        (DIST_DIR / slug / "llms.txt").write_text(
            build_section_llms_txt(slug, label, pages), encoding="utf-8"
        )

    (DIST_DIR / "sitemap.xml").write_text(build_sitemap(pages), encoding="utf-8")
    (DIST_DIR / "robots.txt").write_text(build_robots(), encoding="utf-8")
    (DIST_DIR / "feed.xml").write_text(build_atom_feed(pages), encoding="utf-8")
    (DIST_DIR / "search.json").write_text(build_search_index(pages), encoding="utf-8")
    (DIST_DIR / "advisories.json").write_text(build_advisories_json(pages), encoding="utf-8")
    (DIST_DIR / "advisory-schema.json").write_text(build_advisory_schema(), encoding="utf-8")

    # Versioned API
    api_dir = DIST_DIR / "api" / "v1"
    api_dir.mkdir(parents=True, exist_ok=True)
    (DIST_DIR / "api" / "index.json").write_text(build_api_index(), encoding="utf-8")
    (api_dir / "index.json").write_text(build_api_index(), encoding="utf-8")
    (api_dir / "advisories.json").write_text(build_advisories_json(pages), encoding="utf-8")

    print(f"Built {len(pages)} HTML pages + {len(pages)} .md mirrors → {DIST_DIR}")
    print("  + llms.txt, llms-full.txt, llms-ctx.txt")
    print("  + per-section llms.txt for", ", ".join(s[0] for s in SECTIONS))
    print("  + feed.xml, sitemap.xml, robots.txt")
    print("  + advisories.json, advisory-schema.json, search.json")
    print("  + api/v1/{index,advisories}.json")


if __name__ == "__main__":
    main()
