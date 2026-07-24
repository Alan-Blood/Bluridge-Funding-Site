# Summit Home Loans — Community Landing Page (Render deployment)

A fully functional, self-contained static site (HTML/CSS/JS) for a new-construction
townhome community where **Summit Home Loans** is the preferred lender. Built to run
as-is on [Render](https://render.com) so it can be previewed/emulated end to end.

> The site ships with a **PROTOTYPE** ribbon: the community name (*Harvest Point*),
> plans, pricing, photos, and listing-agent details are placeholder **sample data**.
> Replace them with real listing data before any public launch (see `site-src/CLAUDE.md`
> and `site-src/docs/PROJECT-HANDOFF-OVERVIEW.md`).

## What's here

```
public/        ← the deployable web root (this is what Render serves)
  index.html                     the landing page (QR destination)
  rent-vs-own-calculator.html    ┐
  dpa-impact-calculator.html     ├ three interactive, config-driven calculators
  buydown-comparison-calculator.html ┘
  article-1..13-*.html           13 first-time-buyer guides (SEO/GEO content)
  pricing-config.json            single source of truth for rates/fees/plans
  assets/                        photos & video thumbnails
  ops/admin-pricing.html         internal pricing admin tool (noindexed)
  favicon.svg, robots.txt, 404.html
site-src/      ← source of truth (markdown guides, original pages, docs) + build.py
render.yaml    ← Render Blueprint (static site)
```

`public/` is generated from `site-src/` by `site-src/build.py` (markdown → HTML,
placeholder substitution, link fixing). It's committed so Render needs **no build step**.

## Deploy to Render

### Option A — Blueprint (recommended)
1. Push this repo to GitHub (done).
2. In the Render dashboard: **New → Blueprint**, pick this repo. Render reads
   `render.yaml` and provisions a static site serving `./public`.
3. Click **Apply**. You get a live `https://<name>.onrender.com` URL in ~1 minute.

One-click (after this branch is on your default branch):

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/alan-blood/bluridge-funding-site)

### Option B — Static Site (manual)
**New → Static Site** → connect this repo → set **Publish Directory** to `public`,
leave **Build Command** empty → **Create Static Site**.

## Run locally

```bash
cd public && python3 -m http.server 8080
# open http://localhost:8080/
```
Serve over HTTP (not `file://`) so the pages can `fetch` `pricing-config.json`.

## Regenerate after editing source

```bash
pip install markdown
python3 site-src/build.py     # rewrites everything under public/
```

## What "fully functional" covers here
- Landing page with a working 4-step **payment wizard** (loan-type selection,
  MI/fee math, Reg Z trigger-term disclosures, APR) driven by `pricing-config.json`.
- Three working calculators (rent-vs-own, DPA impact, buydown comparison).
- Lead form that confirms client-side; set `window.LEAD_WEBHOOK_URL` (and GA4) to
  wire it to a CRM in production.
- All 13 guides rendered as branded, mobile-first HTML pages and linked from the
  landing page; internal navigation and back-links resolved.
- Stale-rate suppression, equal-housing footer, and all compliance disclosure blocks
  preserved from the source template.

## Before a real launch
See the checklist in `site-src/docs/PROJECT-HANDOFF-OVERVIEW.md` §7 — real listing
data & photos, real Google reviews, lead webhook + analytics, dynamic UTM'd QR,
and compliance-counsel review.
