# VibeLoom Method Site

This directory is **VibeLoom Method**, the method half of `https://vibeloom.ai/`.
vibeloom.ai is two clearly separate sites on one domain, from two codebases
(decided 2026-12-10):

| Site | Worker | Codebase | Serves |
| --- | --- | --- | --- |
| VibeLoom Method (this) | `method` | this repo, `site/` | `/method` and `/method/*`, nothing else |
| VibeLoom (consulting) | `vibeloom-site` | `ilya-baimetov/vibeloom-consulting`, `site/` | everything else: `/`, `/transform`, `/about`, `/contact`, `/api/*`, root `sitemap.xml`, `llms.txt`, `robots.txt`; owns the `vibeloom.ai` and `www` custom domains |

Worker routes run before a Custom Domain Worker on the same hostname, so the two
`/method` routes reach `method` and the rest of the zone falls through to `vibeloom-site`.
The consulting Worker answers 301 from the old root URLs (`/methodology`, `/implementation`,
`/codae`, `/cod%C3%A6-manifesto`, `/get-started`) to their `/method/...` pages.

**Never deploy this directory as `vibeloom-site`.** That name belongs to the consulting site.

## Routes

Declared in `wrangler.jsonc`, zone `vibeloom.ai`:

```text
vibeloom.ai/method      the method home page
vibeloom.ai/method/*    every other method page and asset
```

Not `vibeloom.ai/method*`: that pattern also matches `/methodology`, which must reach the
consulting Worker's redirect. A route without a trailing wildcard does not match a query
string, so `/method?x=1` reaches the consulting Worker.

**Every method page and asset lives under `/method/`** (in `public/method/`), so the route
list never changes.

| URL | File |
| --- | --- |
| `/method` | `public/method.html` |
| `/method/methodology` | `public/method/methodology.html` |
| `/method/implementation` | `public/method/implementation.html` |
| `/method/codae` | `public/method/codae.html` (the essay) |
| `/method/codae-manifesto` | `public/method/codae-manifesto.html` (the whitepaper) |
| `/method/get-started` | `public/method/get-started.html` |
| `/method/sitemap.xml`, `/method/llms.txt` | `public/method/` (the root ones belong to consulting) |
| `/method/assets/*` | CSS, JS, logos, `og-image.png` |
| not-found page | `public/method/404.html` |

`public/_headers` sets `X-Site: method` on every response, to show which Worker answered.

## Design

VibeLoom UI, the same design system as the consulting site (`vibeloom-design` skill):

- `assets/vl.css`: tokens, base and components, vendored verbatim (byte-identical to the
  consulting site's copy). `assets/vl-layout.css` and `assets/vl-layout.js`: the skill's docs
  layout (sidebar TOC, scroll-spy, mobile drawer), also verbatim. Don't edit vendored files.
- `assets/site.css`: site-only rules (header, footer, page components), prefixed `ms-`.
  `assets/site.js`: theme toggle (`<html data-theme>`, `localStorage["vl-theme"]`, shared with
  the consulting site) and copy buttons.
- Oswald, Inter, JetBrains Mono. No italics anywhere. One crimson accent; solid buttons and
  their hover states use `--vl-brand-strong` (white on `#e84057` fails AA). No emoji, no
  decorative gradients. Diagrams use the `.vl-figure` primitives.

## Shared header, footer and metadata

`scripts/chrome.py` is the single source for each page's `<head>` metadata, header and footer.
Pages carry marked blocks (`<!-- chrome:head -->`, `chrome:nav`, `chrome:foot`) that it
rewrites. Titles use " | " (for example "Methodology | VibeLoom Method"). To add a page, add
it to `PAGES` in that script, then:

```bash
python3 scripts/chrome.py           # rewrite the blocks
python3 scripts/chrome.py --check   # fail if any page is out of date
```

The header: logo (loom mark, "VIBELOOM", "METHOD") to `/method`; Methodology, Implementation,
codæ, GitHub; a divider and the "VibeLoom ↗" switch to `/` (mirrors the consulting site's
"Method ↗" chip); theme toggle; "Get started" as the one solid button.

## Link rules

- Every link and asset reference is absolute: `/method/assets/site.css`, `/method/methodology#compare`.
- No page links to a method URL outside `/method/`. `/` and `/contact` are consulting pages.
- `og:image` and JSON-LD URLs use `https://vibeloom.ai/method/...`.
- BMad: write "BMad Method". No "official", "certified" or "partner"; no BMad logos.

## OG image

`og-image-source.html` renders to `public/method/assets/og-image.png`:

```bash
node scripts/render-og-image.cjs
```

## Preview and deploy

```bash
npm ci
npm run dev                                           # http://localhost:8124/method
npx wrangler versions upload --preview-alias preview  # https://preview-method.ilya-baimetov.workers.dev/method
npm run deploy                                        # wrangler deploy, Worker "method"
```

Cloudflare Workers Builds deploys `method` automatically when a push to `main` changes
files under `site/`. The build runs `python3 scripts/chrome.py --check` before `npm run deploy`.
Check the commit status on GitHub or the build in Cloudflare under **method → Builds**.

## Verify which Worker served a path

```bash
curl -sI https://vibeloom.ai/method | grep -i x-site
```

`X-Site: method` means this Worker answered. No header means the consulting site did.
