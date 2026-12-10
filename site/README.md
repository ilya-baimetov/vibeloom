# VibeLoom Method Site

This directory is the **method** half of `https://vibeloom.ai/`. The domain is
served by two Workers from two codebases:

| Worker | Codebase | Serves |
| --- | --- | --- |
| `method` | this repo, `site/` | the six method routes below |
| `vibeloom-site` | `ilya-baimetov/vibeloom-consulting`, `site/` | everything else: `/`, `/contact`, `/api/*`, root `sitemap.xml`, `llms.txt`, `robots.txt`; owns the `vibeloom.ai` and `www` custom domains |

Worker routes run before a Custom Domain Worker on the same hostname, so these
paths reach `method` while the rest of the zone falls through to `vibeloom-site`.

**Never deploy this directory as `vibeloom-site`.** That name belongs to the
consulting site.

## Routes

Declared in `wrangler.jsonc`, zone `vibeloom.ai`. The leading `*` also covers `www`.

```text
*vibeloom.ai/method*                 /method, /method/* (pages and every asset)
*vibeloom.ai/methodology*            /methodology
*vibeloom.ai/implementation*         /implementation
*vibeloom.ai/codae*                  /codae
*vibeloom.ai/cod%C3%A6-manifesto*    /codæ-manifesto
*vibeloom.ai/get-started*            /get-started
```

**Every new method page and asset goes under `/method/`** (in `public/method/`),
so the route list never grows. The five root-level pages keep their paths only
because they already had them.

## Structure

| Path | Purpose |
| --- | --- |
| `wrangler.jsonc` | Assets-only Worker `method`: no script, bindings, D1 or cron |
| `public/method.html` | `/method`, the method home page |
| `public/*.html` | `/methodology`, `/implementation`, `/codae`, `/codæ-manifesto`, `/get-started` |
| `public/method/` | CSS, logos, `og-image.png`, `sitemap.xml`, `llms.txt` |
| `public/404.html` | not-found page for the method routes |
| `public/_headers` | sets `X-Site: method` on every response |
| `og-image-source.html`, `scripts/render-og-image.cjs` | regenerate `public/method/og-image.png` |

## Link rules

- Every link and asset reference is absolute: `/method/styles.css`, `/methodology#compare`.
  Relative references such as `styles.css` or `index.html` break, because the pages are
  served from more than one path prefix.
- The header logo links to `/` (consulting home); "Method" links to `/method`.
- `/contact` links are fine: the consulting site serves `/contact`.
- Absolute URLs in `<head>` and JSON-LD use `https://vibeloom.ai/method/...` for assets.

## Verify which Worker served a path

```bash
curl -sI https://vibeloom.ai/method | grep -i x-site
```

`X-Site: method` means this Worker answered. No header means the consulting site did.

## Local preview and deploy

```bash
npm ci
npm run dev           # http://localhost:8124/method
npx wrangler deploy --dry-run
npm run deploy        # wrangler deploy, Worker name "method"
```

There is no Git-connected build for `method`; deploy with Wrangler.
