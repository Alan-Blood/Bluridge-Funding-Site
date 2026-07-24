# Summit Home Loans — Community Landing Site (project context for Claude Code)

Reusable, co-branded landing-site **template** for new townhome developments where
Summit Home Loans (Utah mortgage broker, NMLS #1790749) is the preferred lender.
Traffic arrives via a yard-sign QR code → ~100% mobile. First deployment: a Weber
County, UT townhome community. **Read `docs/PROJECT-HANDOFF-OVERVIEW.md` first** — it
has the full business context, file map, math engine, and compliance guardrails.

## Where things live
- `pages/` — deployable static site. Entry point = `landing-page-prototype.html`
  (the QR destination). Plus 3 calculators, `pricing-config.json`, and `assets/`.
  All pages fetch `pricing-config.json` at load (serve over HTTP, not file://).
- `ops/` — `admin-pricing.html` (internal, noindexed — put behind auth), config + JSON schema.
- `articles/` — 13 SEO/GEO articles + `/assistance` copy (CMS-ready markdown).
- `docs/` — handoff overview, performance audit, SEO/GEO review, disclosure framework.

## Brand (matches summithomeloans.com marketing)
Navy `#1B3A5C` base · royal blue `#1256C4` CTAs (white text) · lime `#A8C820` on-navy
accents · Rajdhani display font (logo wordmark + headings) · system stack for body.
Logo is an inline SVG lockup (mountain + roofline + window). No gold anywhere.

## Guardrails — DO NOT break without checking docs (these are legal, not stylistic)
- Every displayed payment/rate carries its full Reg Z trigger-term disclosure block + APR.
- Calculator rates are consumer-entered / config-sourced, never "our current rate" pre-filled.
  Stale-rate suppression (>7 days) is a compliance feature — keep it.
- "may qualify" never "you qualify"; DPA = "offered by agencies, not Summit; funds limited".
- No RESPA affiliated-business disclosure (there is NO affiliation — adding one is wrong).
- Property info attributed to the listing agent; Summit = "financing services only"
  (Utah real-estate licensing line). Keep white-on-blue CTA contrast (AA).

## Before launch
Replace every `[bracket]` placeholder; real Google reviews; build `/terms`; set
`window.LEAD_WEBHOOK_URL` + GA4; UTM'd dynamic QR; compliance-counsel review.
Full checklist in `docs/PROJECT-HANDOFF-OVERVIEW.md` §7.
