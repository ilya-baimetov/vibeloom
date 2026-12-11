#!/usr/bin/env python3
"""Inject the shared head, header and footer into every method page.

One source for the page chrome, so every page carries the same header and footer.
Each page has three marked blocks that this script rewrites in place:

    <!-- chrome:head -->  ... <!-- /chrome:head -->   metadata, fonts, CSS, theme init
    <!-- chrome:nav -->   ... <!-- /chrome:nav -->    skip link + site header
    <!-- chrome:foot -->  ... <!-- /chrome:foot -->   footer + scripts

Usage (from site/):  python3 scripts/chrome.py          rewrite all pages
                     python3 scripts/chrome.py --check  fail if any page is out of date
Every method page and asset lives under /method/ (decided 2026-12-10).
"""
import html
import re
import sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
ORIGIN = "https://vibeloom.ai"
OG_IMAGE = f"{ORIGIN}/method/assets/og-image.png"
GITHUB = "https://github.com/ilya-baimetov/vibeloom"

CODAE = 'cod<span class="ae">æ</span>'

# Header items in order. key -> (href, label html). "Get started" is the solid button.
NAV = [
    ("methodology", "/method/methodology", "Methodology"),
    ("implementation", "/method/implementation", "Implementation"),
    ("codae", "/method/codae", f'<span class="codae">{CODAE}</span>'),
]

PAGES = {
    "method.html": dict(
        url="/method", nav=None, docs=True, og_type="website",
        title="VibeLoom Method | Contract-Driven Agentic Engineering",
        description="VibeLoom is contract-driven agentic engineering, the next step beyond spec-driven development. A living contract stack generates, evaluates and reconciles AI-coded systems as they evolve. Compare it with GitHub Spec Kit, AWS Kiro, OpenSpec and Tessl.",
        og_description="The next step beyond spec-driven development. A living contract stack that generates, evaluates, and reconciles AI-coded systems as they evolve.",
        twitter_description="The next step beyond spec-driven development. A living contract stack that governs AI-coded systems as they evolve.",
        keywords="contract-driven agentic engineering, spec-driven development, AI agent governance, drift detection, Claude Code",
    ),
    "method/methodology.html": dict(
        url="/method/methodology", nav="methodology", docs=True, og_type="article",
        title="Methodology | VibeLoom Method",
        description="The VibeLoom methodology: a five-tier contract stack, five operating modes and six status categories. Contract-driven agentic engineering is the next step beyond spec-driven development.",
        og_description="Five-tier contract stack, five operating modes, six status categories. Beyond spec-driven development.",
        keywords="contract-driven methodology, spec-driven development, drift detection, contract stack, AI agent governance",
        published="2026-04-17T00:00:00Z", modified="2026-05-06T00:00:00Z",
    ),
    "method/implementation.html": dict(
        url="/method/implementation", nav="implementation", docs=True, og_type="article",
        title="Implementation | VibeLoom Method",
        description="How VibeLoom is built: the Claude Code / Codex Skill, the zero-dependency Python engine, and the runtime substrate that ties them together.",
        og_description="The Claude Code / Codex Skill, the zero-dependency Python engine, and the runtime substrate.",
        keywords="vibeloom-engine, Claude Code skill, deterministic substrate, contract graph, approval traces, dispatch plan",
        published="2026-04-17T00:00:00Z", modified="2026-05-06T00:00:00Z",
    ),
    "method/get-started.html": dict(
        url="/method/get-started", nav="get-started", docs=True, og_type="article",
        title="30-minute on-ramp | VibeLoom Method",
        description="The 30-minute on-ramp to VibeLoom. Install, bootstrap a vibe project, generate, ship. Plus brownfield import and mode upgrades. Python 3.10+ is the only requirement, with no runtime dependencies.",
        og_description="Install, bootstrap a vibe project, generate, ship. Plus brownfield import and mode upgrades. Python 3.10+ only.",
        twitter_description="Install, bootstrap, generate, ship. Plus brownfield import and mode upgrades.",
        keywords="VibeLoom getting started, vibe mode, install, brownfield import, contract-driven, Claude Code Skill",
    ),
    "method/codae.html": dict(
        url="/method/codae", nav="codae", docs=True, og_type="article",
        title="codæ: the manifesto | VibeLoom Method",
        description="A 2026 essay that introduces codæ (contract-driven agentic engineering): how to keep agentic codebases coherent when generation outpaces comprehension. This is the short version; the full whitepaper with bibliography is at /method/codae-manifesto.",
        og_description="The path to dark-factory AI coding: coding goes lights-out, intent stays mendable. The contract is what humans hold while agents compile it into production systems. Whitepaper, May 2026.",
        twitter_description="The path to dark-factory AI coding. Coding goes lights-out, intent stays mendable. The contract is what humans hold while agents compile.",
    ),
    "method/codae-manifesto.html": dict(
        url="/method/codae-manifesto", nav="codae", docs=True, og_type="article",
        title="codæ: the full whitepaper | VibeLoom Method",
        description="A 2026 manifesto for codæ: contract-driven agentic engineering for dark-factory AI coding. Contract in, production system out. Humans mend the contract; agents operate the factory. Grounded in 2026 evidence from Spotify, BCG Platinion, Anthropic, Sequoia, Karpathy.",
        og_description="Contract-driven agentic engineering: the control surface for dark-factory software development. Contract in, production system out. Humans mend; agents operate the factory.",
        twitter_description="A manifesto for contract-driven agentic engineering. Contract in. Production system out.",
    ),
    "method/404.html": dict(
        url=None, nav=None, docs=False, og_type=None, noindex=True,
        title="Not found | VibeLoom Method",
        description="The page you were looking for doesn't exist.",
    ),
}


def esc(s):
    return html.escape(s, quote=True)


def head(p):
    t, d = esc(p["title"]), esc(p["description"])
    out = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        f"<title>{t}</title>",
        f'<meta name="description" content="{d}">',
    ]
    if p.get("keywords"):
        out.append(f'<meta name="keywords" content="{esc(p["keywords"])}">')
    out.append('<meta name="author" content="Ilya Baimetov">')
    if p.get("noindex"):
        out.append('<meta name="robots" content="noindex, follow">')
    else:
        url = ORIGIN + p["url"]
        ogd = esc(p.get("og_description", p["description"]))
        twd = esc(p.get("twitter_description", p.get("og_description", p["description"])))
        out += [
            '<meta name="robots" content="index, follow, max-image-preview:large">',
            f'<link rel="canonical" href="{url}">',
            f'<meta property="og:type" content="{p["og_type"]}">',
            '<meta property="og:site_name" content="VibeLoom Method">',
            '<meta property="og:locale" content="en_US">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:title" content="{t}">',
            f'<meta property="og:description" content="{ogd}">',
            f'<meta property="og:image" content="{OG_IMAGE}">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            '<meta property="og:image:alt" content="VibeLoom Method | Contract-Driven Agentic Engineering">',
        ]
        if p.get("published"):
            out += [
                '<meta property="article:author" content="Ilya Baimetov">',
                f'<meta property="article:published_time" content="{p["published"]}">',
                f'<meta property="article:modified_time" content="{p["modified"]}">',
            ]
        out += [
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{t}">',
            f'<meta name="twitter:description" content="{twd}">',
            f'<meta name="twitter:image" content="{OG_IMAGE}">',
        ]
    out += [
        '<link rel="icon" type="image/svg+xml" href="/method/assets/vibeloom-logo-loom.svg">',
        '<link rel="preload" href="/method/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=JetBrains+Mono:wght@400;600&display=swap">',
        '<link rel="stylesheet" href="/method/assets/vl.css">',
    ]
    if p["docs"]:
        out.append('<link rel="stylesheet" href="/method/assets/vl-layout.css">')
    out += [
        '<link rel="stylesheet" href="/method/assets/site.css">',
        '<script>(function(){try{var s=localStorage.getItem("vl-theme");document.documentElement.dataset.theme=s==="dark"?"dark":"light";}catch(e){}})();</script>',
    ]
    return "\n".join(out)


def logo(cls="ms-logo"):
    return (f'<a class="{cls}" href="/method" aria-label="VibeLoom Method home">'
            '<img src="/method/assets/vibeloom-logo-loom.svg" alt="" width="28" height="28">'
            '<span class="ms-logo__wm">VibeLoom</span><span class="ms-logo__tag">Method</span></a>')


def nav(p):
    cur = p.get("nav")

    def item(key, href, label, extra=""):
        ac = ' aria-current="page"' if key == cur else ""
        return f'<a href="{href}"{extra}{ac}>{label}</a>'

    links = [item(k, h, l) for k, h, l in NAV]
    gh = f'<a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>'
    gs_ac = ' aria-current="page"' if cur == "get-started" else ""
    lines = [
        '<a class="ms-skip" href="#main">Skip to content</a>',
        '<nav class="ms-nav" aria-label="Primary">',
        '  <div class="ms-wrap ms-nav__in">',
        "    " + logo(),
        '    <div class="ms-nav__links">',
        *["      " + l for l in links],
        "      " + gh,
        '      <span class="site-sep" aria-hidden="true"></span>',
        '      <a class="site-switch" href="/" title="VibeLoom consulting">VibeLoom <span aria-hidden="true">&#8599;</span></a>',
        '      <button class="ms-toggle" type="button" data-theme-toggle aria-label="Switch between day and night mode" title="Day / night">',
        '        <svg class="ms-toggle__moon" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round">',
        '          <path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
        '        </svg>',
        '        <svg class="ms-toggle__sun" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">',
        '          <circle cx="12" cy="12" r="4"/>',
        '          <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
        '        </svg>',
        '      </button>',
        f'      <a class="vl-btn vl-btn--solid vl-btn--sm" href="/method/get-started"{gs_ac}>Get started</a>',
        '      <details class="ms-menu">',
        '        <summary aria-label="Open menu">Menu</summary>',
        '        <div class="ms-menu__panel">',
        *["          " + l for l in links],
        "          " + gh,
        f'          <a href="/method/get-started"{gs_ac}>Get started</a>',
        '          <a class="ms-menu__site" href="/">VibeLoom site <span aria-hidden="true">&#8599;</span></a>',
        "        </div>",
        "      </details>",
        "    </div>",
        "  </div>",
        "</nav>",
    ]
    return "\n".join(lines)


def foot(p):
    lines = [
        '<footer class="ms-foot">',
        '  <div class="ms-wrap ms-foot__in">',
        "    " + logo(),
        *[f'    <a href="{h}">{l}</a>' for _, h, l in NAV],
        '    <a href="/method/get-started">Get started</a>',
        f'    <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>',
        '    <a href="mailto:info@vibeloom.ai">info@vibeloom.ai</a>',
        '    <a href="/">VibeLoom consulting <span aria-hidden="true">&#8599;</span></a>',
        "  </div>",
        '  <div class="ms-wrap ms-foot__legal">&copy; 2026 VibeLoom · Contract-driven agentic engineering · v0.3 · MIT licensed · Built by Ilya Baimetov.</div>',
        "</footer>",
    ]
    if p["docs"]:
        lines.append('<button class="vl-scrolltop" type="button" aria-label="Scroll to top">&#8593;</button>')
        lines.append('<script src="/method/assets/vl-layout.js" defer></script>')
    lines.append('<script src="/method/assets/site.js" defer></script>')
    return "\n".join(lines)


BLOCKS = {"head": head, "nav": nav, "foot": foot}


def render(text, p):
    for name, fn in BLOCKS.items():
        pat = re.compile(rf"<!-- chrome:{name} -->.*?<!-- /chrome:{name} -->", re.S)
        if not pat.search(text):
            raise SystemExit(f"missing chrome:{name} markers")
        block = f"<!-- chrome:{name} -->\n{fn(p)}\n<!-- /chrome:{name} -->"
        text = pat.sub(lambda m: block, text, count=1)
    return text


def main():
    check = "--check" in sys.argv
    stale = []
    for rel, p in PAGES.items():
        f = PUBLIC / rel
        old = f.read_text(encoding="utf-8")
        new = render(old, p)
        if new != old:
            stale.append(rel)
            if not check:
                f.write_text(new, encoding="utf-8")
    pages = {str(f.relative_to(PUBLIC)) for f in PUBLIC.rglob("*.html")}
    unknown = pages - set(PAGES)
    if unknown:
        raise SystemExit(f"pages without chrome config: {sorted(unknown)}")
    if check and stale:
        raise SystemExit(f"out of date: {stale}")
    print(("up to date" if check else "rewrote") + f": {stale if not check else len(PAGES)}")


if __name__ == "__main__":
    main()
