# Full Site SEO & GEO Optimization Review
## Summit Home Loans — Community Landing Site Template

**Prepared:** July 23, 2026 · Covers every deliverable in the project: landing page, 3 calculators, 13 articles, assistance page, admin tool

---

# 1. What's now implemented (verified in the files)

## 1.1 Landing page — structured data added this round
The landing page now ships a validated JSON-LD `@graph` with six entities:

| Entity | Purpose | Notes |
|---|---|---|
| `MortgageBroker` (LocalBusiness subtype) | The core local-SEO entity: NAP, NMLS as `identifier`, `areaServed`, `knowsAbout`, `sameAs` | **Deliberately no self-serving `aggregateRating`** — ineligible for rich results since 2019 and a spam signal |
| `Person` (Dillan) | E-E-A-T for YMYL: NMLS identifier, photo, employer link | Referenced as `employee` from the business and as `author` from every article |
| `WebPage` + `WebSite` | Entity graph glue; `dateModified` freshness signal | `dateModified` should update from the pricing-config publish date at build |
| `BreadcrumbList` | SERP breadcrumb + hierarchy | Home → Communities → [Community] |
| `FAQPage` | Mirrors the 7 on-page FAQs verbatim | No FAQ rich results for mortgage sites (Google restricted them in 2023) — this is **AI-extraction markup**, and the answers were written as self-contained quotable passages for exactly that reason |

Also added: `rel=canonical`, full Open Graph + Twitter Card tags (needed for the QR page — these are what render when buyers text the link to a spouse, which is a primary share path for this demographic).

## 1.2 Already-strong foundations (from earlier rounds)
Answer-first FAQ copy using researched People-Also-Ask phrasings; question-form headings; the "as of [date]" freshness pattern wired to the pricing config (visible dates are both a compliance and a GEO freshness signal); system font stack + zero third-party scripts above the fold (Core Web Vitals); 13 articles with answer-first openings, data tables, FAQ blocks, NMLS-credentialed bylines, and primary-source citations — the exact structure (statistics + citations + quotable passages) the Princeton GEO study measured at +28–41% generative-engine visibility.

---

# 2. Schema map — what each page type needs at build

| Page | Required JSON-LD | Status |
|---|---|---|
| Landing page | MortgageBroker + Person + WebPage/WebSite + BreadcrumbList + FAQPage | ✅ Implemented |
| Articles (all 13) | `Article` + `Person` (author) + `BreadcrumbList` + `FAQPage` (from each FAQ section) | Template below — apply at build |
| /assistance | `WebPage` + `FAQPage` + BreadcrumbList | Use FAQ from the copy doc |
| Calculators | `WebPage` + `SoftwareApplication` (optional) + BreadcrumbList | Low priority; canonical + noindex decision below |
| Video watch pages (when built) | `VideoObject` + full transcript on-page | Template below |
| Admin page | **`noindex, nofollow` + robots disallow + auth** | Never crawlable |

## 2.1 Article JSON-LD template (paste per article, fill brackets)
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "headline": "[Article H1]",
      "description": "[Meta description]",
      "author": { "@id": "https://summithomeloans.com/#dillan" },
      "publisher": { "@id": "https://summithomeloans.com/#business" },
      "datePublished": "[YYYY-MM-DD]",
      "dateModified": "[YYYY-MM-DD — update on every quarterly verification sweep]",
      "mainEntityOfPage": "https://summithomeloans.com/guides/[slug]/",
      "image": "https://summithomeloans.com/guides/[slug]/hero.jpg",
      "about": [{ "@type": "Thing", "name": "[primary topic, e.g. down payment assistance]" }]
    },
    { "@type": "FAQPage", "mainEntity": [ /* each FAQ Q&A from the article, verbatim */ ] },
    { "@type": "BreadcrumbList", "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://summithomeloans.com/" },
      { "@type": "ListItem", "position": 2, "name": "First-Time Buyer Guides", "item": "https://summithomeloans.com/guides/" },
      { "@type": "ListItem", "position": 3, "name": "[Article short title]" } ] }
  ]
}
```

## 2.2 VideoObject template (one watch page per video)
```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "[Video title]",
  "description": "[1-2 sentence description]",
  "thumbnailUrl": "https://summithomeloans.com/videos/[slug]/thumb.jpg",
  "uploadDate": "[YYYY-MM-DD]",
  "duration": "PT1M30S",
  "embedUrl": "https://www.youtube.com/embed/[VIDEO_ID]",
  "publisher": { "@id": "https://summithomeloans.com/#business" }
}
```
Rules that make video indexing actually work: the video must be the **main content** of its watch page (unique title/description per page), publish the **full transcript on the page** (AI engines index text, not audio), use facade loading for the embed, and put timestamps in the YouTube description. The landing page's embedded videos won't index — the watch pages are what rank, and YouTube itself is the #2 most-cited domain in AI Overviews, so the channel is its own GEO asset.

---

# 3. Site architecture & internal linking (the part that compounds)

**URL structure (build target):**
```
summithomeloans.com/
├── /communities/[community-slug]/          ← landing page (QR target with UTMs)
│   ├── /payment  /assistance  /tour  /community  /videos  /terms
├── /guides/                                ← article hub (index page listing all 13)
│   ├── /utah-20000-first-time-buyer-grant-townhomes/
│   ├── /how-much-house-can-you-afford-northern-utah/
│   ├── ... (one folder per article, slug = target query)
└── /calculators/buydown-comparison/  /rent-vs-own/  /down-payment-assistance/
```
Keep everything on **summithomeloans.com paths** (not orphan domains) so the articles' authority feeds the community pages and vice versa.

**Internal-link matrix (each article already contains these hooks — make them real URLs at build):**

- Every article → its matching **calculator** (affordability→wizard, rent-vs-buy→rent-vs-own calc, programs→DPA calc) and → the **community page** via one contextual line ("new townhomes in Weber County from the $300s").
- Landing page guides section → all 6 priority articles (implemented); article hub → all 13.
- Article cross-links: $20K grant ↔ county programs ↔ credit score; monthly-cost ↔ rent-vs-buy ↔ affordability; timeline ↔ 16 questions; Hill AFB ↔ moving-to-Ogden; townhome-vs-house ↔ HOA fees. Two to four contextual cross-links per article — no more.
- Every payment figure in every article footnotes to the **/terms** page pattern.

**Calculator indexing decision:** index the calculator pages (they target real queries — "buydown calculator," "rent vs own calculator utah") with unique titles/descriptions, but keep their disclaimer blocks server-rendered so crawlers always see the compliance text with the tool.

---

# 4. Technical SEO checklist for deployment

**robots.txt (template):**
```
User-agent: *
Allow: /
Disallow: /admin-pricing
Disallow: /api/

Sitemap: https://summithomeloans.com/sitemap.xml
```
Do NOT block AI crawlers (GPTBot, ClaudeBot, PerplexityBot, Google-Extended) — being read by them is the point of GEO. Skip llms.txt (no engine uses it; confirmed non-functional).

**sitemap.xml:** all community pages, guides, calculators; `lastmod` from real modification dates (tie articles' lastmod to the quarterly verification sweep so freshness is honest).

**Per-page must-haves:** unique `<title>` (≤60 chars, query-led) and meta description (the article files' opening sentences are written to be croppable into meta descriptions); one `<h1>` per page; canonical on every page; descriptive image alt text; `lang="en"` (add `es` variants when the Spanish toggle ships).

**Performance (QR traffic is ~100% mobile):** hero images as AVIF/WebP with explicit width/height (CLS), facade-loaded YouTube embeds, zero third-party JS above the fold, targets LCP ≤ 2.0s / INP ≤ 200ms / CLS ≤ 0.1 measured in PageSpeed Insights **field data** after launch — lab scores don't count.

**Measurement wiring (from the earlier plan, restated as launch blockers):** dynamic QR with `utm_medium=qr-code` verified in GA4 Realtime *before* the sign prints; GA4 events for wizard steps, calculator completions, tel: taps, lead submits; DNI call tracking with the canonical number preserved in schema/GBP; GA4 segment for AI referrers (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com).

---

# 5. Off-site checklist (half of GEO happens off your site)

1. **Google Business Profile:** categories "Mortgage Broker"/"Loan Officer," services listed including "down payment assistance," weekly posts during the campaign, review velocity ≥1/month with responses. GBP now feeds Google's AI answers directly.
2. **NAP consistency:** one canonical name/address/phone across site, GBP, NMLS Consumer Access, Yelp, Zillow Lender — and the `sameAs` array in the schema (fill the placeholder URLs; each one is an entity-verification signal AI can check).
3. **YouTube channel:** publish the financing video track with proper titles/descriptions/captions — the #2 most-cited AI Overviews domain is a distribution channel you own.
4. **Third-party corroboration:** local news/PR at community launch, chamber listing, genuinely helpful (non-promotional) participation where Ogden-area homebuying is discussed — Reddit citations in AI Overviews grew ~450% in 2025; AI engines cite communities, not just brands.
5. **NMLS Consumer Access links** from the site (already in every footer) — the one entity source AI always trusts for lenders.

---

# 6. Maintenance cadence (freshness is a ranking input here)

| Item | Cadence | Owner |
|---|---|---|
| Rates in pricing config | 2–3×/week | Dillan (admin page enforces staleness) |
| SB240 funding status | Monthly during marketing | LO team |
| Article "verified" dates + program figures | Quarterly sweep; bump `dateModified` only when actually re-verified | Marketing |
| MI grid | Quarterly | PLM |
| Tax rate | Annually (certified rates) | PLM |
| AI citation audit (ask ChatGPT/Perplexity/Gemini the 10 target queries, record who's cited) | Monthly | Marketing |
| GBP posts + review responses | Weekly / as received | Marketing |

---

# 7. Gap list — what still needs a human before launch

1. **Fill every bracket:** community name/city, sameAs URLs, GBP link, street address, agent details, real photos with alt text, article hero images.
2. **Real Google reviews** into the reviews section (text excerpts + link out — no review schema).
3. **Video production** + watch pages with transcripts (templates above).
4. **/terms page** populated from the pricing config's current offer (footnote targets exist everywhere already).
5. **OG images** (1200×630) per page — the QR page's og-hero.jpg especially, since text-to-spouse is a primary share path.
6. **Search Console + Bing Webmaster** verification at launch (Bing powers ChatGPT's browsing — submitting the sitemap there is a GEO action, not an afterthought).
7. **Article hub index page** at /guides/ (13 cards, one paragraph of intro copy targeting "first time home buyer guides utah").

---

*Companion files: 13 article markdown files (SEO-ready copy), landing-page-prototype.html (schema implemented), pricing-config system (freshness engine), seo-geo-content-plan-and-design-review.md (keyword research), assistance-page-copy.md.*
