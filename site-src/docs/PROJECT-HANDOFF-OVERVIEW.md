# PROJECT HANDOFF — Summit Home Loans Community Landing Site
## Comprehensive overview for AI-assisted design review & finalization

**Purpose of this document:** give a reviewing AI (or human team) complete context to evaluate, refine, and finalize this site without re-deriving decisions or accidentally breaking constraints that exist for legal reasons. Read the **Compliance Guardrails** section before proposing any change to copy, numbers, or disclosures.

---

# 1. Business Context & Goals

**Who:** Summit Home Loans, LLC — Utah mortgage broker, NMLS #1790749. Face of the campaign: Dillan Lewis, Co-Founder & Principal Broker, NMLS #1337516, phone 801-678-5347. Positioning: "Hometown service, wholesale pricing."

**What:** A reusable landing-site **template** for new townhome developments where Summit is the exclusive **preferred lender**. There is **no ownership or financial affiliation** between Summit, the builder, or the listing agent — Summit provides marketing expertise and reduced fees; the builder offers buyers up to **$15,000 in incentives** (usable for closing costs, permanent or temporary rate buydowns, or premium upgrades) **only when financing through Summit**. First deployment: a Weber County, Utah townhome community, plans at $389,000 / $409,000 / $419,000 ("priced from the $300s").

**Traffic source:** a yard sign with a QR code ("Scan to see your monthly payment" / "Zero down payment options" / "You could own for less than you rent" in script — this tagline is the campaign signature). Traffic is therefore ~100% mobile, often someone parked at the curb.

**Goals in priority order:** (1) lead generation for Summit — calls/texts to Dillan, wizard lead captures, pre-qual starts; (2) property conversion — self-guided tour bookings (NterNow-style: ID verify → 2FA → one-time door code) and agent showings; (3) education/trust that positions Summit as the obvious lender; (4) reusability — new community spins up by editing a JSON config, not code.

**Target customer:** 28–40 first-time buyers — married couples and single women (single women ≈ 25% of FTBs per NAR) — currently renting at $1,600–$2,200/mo, worried they can't qualify (down payment, credit, student loans). Secondary: military/veterans (Hill AFB is 10–20 min away; ~13,000 veterans in Weber County). Their #1 blocker is *belief*, not rates — the design philosophy is **honesty as the conversion strategy**: full itemized payments (never teaser numbers), repayment obligations shown next to benefits, downsides acknowledged.

**Conversion ladder:** ungated payment answer → guided wizard result → "text me this breakdown" lead capture → call/text Dillan → tour booking → pre-approval. Sticky mobile bar (Payment · Tour · Call/Text) keeps a one-tap conversion available everywhere. Target: 8–10% aggregate micro-conversion on QR traffic.

---

# 2. File Inventory (all deliverables)

## Consumer pages (self-contained HTML, shared design system, no external JS)
| File | Role |
|---|---|
| `landing-page-prototype.html` | THE QR destination. Sections: hero (aerial photo bg + payment promise) → incentive tiles → **guided payment wizard** → self-tour steps → dual-track videos → floor plans w/ Reg Z disclosure block → community/HOA → DPA banner → team → reviews → guides hub → FAQ → compliance footer → sticky bar. Contains the JSON-LD schema graph and fetches `pricing-config.json`. |
| `buydown-comparison-calculator.html` | Compares: no buydown (incentive→costs/upgrades) vs. permanent buydown vs. temporary (2/1, 1/1, 1/0 selectable). Cumulative-cost chart incl. cash-to-close, full 30-yr payment table, IPC-cap enforcement, lead-capture form w/ TCPA consent. |
| `rent-vs-own-calculator.html` | "The honest math": full PITI+HOA+MI+maintenance vs. rent w/ increases; equity net of 6% selling costs; editable appreciation (stress-testable to negative); verdict can favor renting; chart + table view. |
| `dpa-impact-calculator.html` | Stack picker: UHC+6% second+SB240 / UHC+3.5% deferred+SB240 / FHA+Chenoa 5% / FHA+Chenoa 3.5% forgivable — vs. no-assistance baseline. Shows cash-to-close, payment incl. second-lien payments, repayment obligations, eligibility per stack. Assistance sized to actual need, not program maximums. |

## Operations
| File | Role |
|---|---|
| `pricing-config.json` + `pricing-config.schema.json` | Single source of truth for all market data: rates per program (w/ PPE-source reference + assumptions + as-of date), FICO×LTV conventional PMI grid, FHA/VA/USDA fee tables, tax/insurance/HOA, plans, incentive, DPA facts w/ verified dates, PLM review metadata. All four consumer pages fetch it (graceful fallback to matching hardcoded defaults). |
| `admin-pricing.html` | Internal editor (noindexed): freshness dashboard w/ staleness thresholds, pre-publish validation (blocks on missing rate source / missing PLM attestation / expired incentive), versioned publish = the ad-record archive. **If rates exceed `staleAfterDays` (7), all consumer pages suppress payment examples and show "call for current pricing."** |

## Content (13 SEO/GEO articles, markdown, ready for CMS)
`article-1` $20K grant/townhomes · `article-2` affordability by income tier · `article-3` HOA fees line-by-line · `article-4` student loans & DTI · `article-5` Hill AFB BAH-vs-mortgage · `article-6` all Weber/Davis programs + stacks · `article-7` monthly cost of a $389K townhome · `article-8` rent-vs-buy Ogden break-even · `article-9` townhome vs. house (incl. downsides) · `article-10` credit score map · `article-11` new-construction timeline · `article-12` 16 questions before buying · `article-13` moving to Ogden. **Format contract (do not break):** answer-first opening ¶ that fully resolves the query, question-form H2s from People-Also-Ask research, a data table, FAQ block, Dillan byline w/ NMLS, primary-source links, "verified July 2026" stamp, compliance footer.

## Strategy & reference docs
`summit-landing-page-strategy-brief.md` (original full brief: competitor survey, personas, architecture) · `weber-county-dpa-program-summary.md` (program research w/ sources; excludes Own in Ogden & Home$tart per client) · `incentive-and-disclosure-framework.md` (REQUIRED vs RECOMMENDED vs SKIP disclosure map) · `assistance-page-copy.md` (/assistance consumer copy) · `seo-geo-content-plan-and-design-review.md` (keyword clusters) · `site-seo-geo-optimization-review.md` (schema templates, robots/sitemap, cadences) · `website-performance-audit.md` (full 10-area audit; critical + quick-win fixes ALREADY APPLIED).

---

# 3. Design System

**Tokens (Summit brand — matches summithomeloans.com marketing: royal blue + lime green + navy on white):** navy `#1B3A5C` (base/headers; hover `#254B73`; deep `#0F2740`), **royal blue `#1256C4`** (CTA fill; hover/accent-text `#0C43A0`), **lime `#A8C820`** (on-navy accents: hero script tagline, highlights, tile borders), ink `#1c2733`/`#4a5a6a`/`#5d6b78` (last darkened from `#7b8894` for AA), surface `#fcfcfb`, card white, line `#e4e7ea`, radius 12–16px. **CTA buttons: white text on royal blue** (6.66:1 — passes AA; the earlier gold scheme was retired at the client's request). Review-star glyphs use rating-amber `#E8A200` (a rating convention, not brand chrome). Chart series colors are CVD-validated: 2-series `#2F66B3` (blue) / `#1F9469` (green); 3-series adds `#D2603A` (coral) — no gold anywhere. System font stack (intentional — zero font-loading cost). The script-italic "You could own for less than you rent" is reserved as the campaign accent.

**Principles:** mobile-first at 375–390px; numbers are the visual heroes; one idea per screen-height; ≥48–52px tap targets; `:focus-visible` outlines everywhere; charts always have a table-view toggle, hover tooltips, direct labels, single axis; real photos over stock (aerial drone shot slotted as hero bg + community photo + og:image at `assets/community-aerial.jpg`; "Common Misconceptions" video thumb at `assets/video-common-misconceptions.jpg`; Dillan headshot from summithomeloans.com w/ initials fallback).

**Wizard UX (the core interaction — protect it):** No payment is quoted until 5 questions are answered (first-time buyer? → military? → credit band + gross income + cash available → plan). Routing: military→VA (funding-fee tiers, no MI); 700+→conventional (FICO/LTV PMI grid, auto-termination at 78% LTV modeled); 580–699→FHA (UFMIP financed + life-of-loan MIP); **below 580 → NO payment shown**, empathetic "credit game plan" call path instead. Income → payment-to-income check worded as "within the range programs allow" — **never "you qualify."** Cash below minimum down → DPA pathway note. Result shows itemized payment, then lead capture ("text me this breakdown," TCPA consent, scenario payload attached), then the full Reg Z disclosure block.

---

# 4. The Math Engine (shared logic)

P&I: standard 360-month amortization. Payment always = P&I + taxes (price × config rate ÷ 12) + insurance + HOA + MI. **Every displayed payment includes all of these — this completeness is both brand and Reg N compliance.** MI: conventional from the FICO×LTV grid w/ termination month computed at 78% LTV; FHA 1.75% UFMIP financed + 0.50/0.55% annual (life-of-loan at <10% down); VA funding fee 2.15/1.50/1.25% financed, no MI, disability-exempt (exemption question is a known TODO); USDA 1%/0.35%. **Estimated APR: an IRR solver** — solves the monthly rate equating PV(P&I + MI stream) to loan minus $2,500 est. prepaid finance charges; disclosed as estimated. Interested-party contribution caps enforced everywhere: conventional 3% (<10% down)/6%; FHA 6%; VA 4%; USDA 6% — excess incentive routes to upgrades with a plain-English note. Temporary buydown cost = sum of payment differentials; shortfall vs. incentive is flagged, never hidden. **Known accepted variance:** the buydown calculator uses a flat 0.50% PMI (it doesn't collect FICO) vs. the wizard's grid → ~$16/mo difference on the same home; both labeled estimates.

---

# 5. COMPLIANCE GUARDRAILS — read before changing anything

These are legal requirements or deliberate risk decisions, not style choices. A reviewing AI should treat them as **invariants** and flag (not silently "improve") any conflict:

1. **Reg Z trigger terms (12 CFR 1026.24(d)):** any stated payment amount, down-payment %, term, or finance charge REQUIRES the full set nearby: down payment $ and %, repayment terms over the full 360 months (including when PMI drops), and the **APR, using that term**. Implemented as the disclosure blocks under the plan cards and inside every wizard result. Buydown displays must always show every rate period + the note rate for the remainder (commentary 24(c)-3). **Never surface a payment or teaser rate without its block.**
2. **Consumer-entered rates:** calculators label the rate "example rate you enter — not a rate offered by Summit." Pre-populating "our current rate" converts the tool into a rate advertisement (APR + actually-available requirements). The pricing-config rates ARE PPE-sourced with recorded assumptions for exactly this reason. The stale-rate suppression (>7 days → no payment examples) is a compliance feature — do not remove.
3. **Reg N / MAP Rule:** never misstate whether taxes/insurance are included (we include everything and say so); never compare a temporary-buydown payment to rent or to full-term payments without the full-term payment shown; never imply government affiliation when describing DPA ("offered by government agencies and independent providers, not by Summit… not affiliated with or endorsed by any government agency" — this exact framing recurs).
4. **Preferred-lender incentive:** always paired with "**You are free to obtain financing from any lender you choose; the incentive will not apply to outside financing.**" No RESPA Affiliated-Business disclosure exists **because there is no affiliation — do not add one** (it would falsely imply affiliation). Client explicitly wants **no over-disclosure**: one consolidated footer block + /terms pattern, not per-section legal boilerplate.
5. **Utah real-estate licensing line (R162-2c-301a):** Summit may not advertise real estate for sale, do CMAs, or advise on price. The compliant structure: property info (prices, plans, HOA, availability) is **attributed to the listing agent/brokerage** with their contact and role; Summit's role is "financing services only." The team section's role-separation copy and the footer attribution block implement this — keep property CTAs routed to the agent, financing CTAs to Dillan.
6. **Language rules:** "may qualify," never "you qualify"; "estimates for illustration only; not an offer of credit, rate quote, prequalification, or commitment to lend; not all applicants will qualify"; DPA amounts always with "funds are limited / first-come, first-served / verified [date]"; NMLS #1790749 + #1337516 + nmlsconsumeraccess.org + "Licensed in Utah… not an offer to extend credit in any other state" + Equal Housing **Opportunity** (not "Lender" — that's for banks) on every consumer page. TCPA consent + STOP language on every phone-collecting form.
7. **Verified-date discipline:** every program figure carries a verified-as-of date; SB240 funding status is checked monthly; nothing urgency-flavored ships without current verification. The admin tool's PLM attestation checkbox = Utah's required marketing review — publishing must stay gated on it.

---

# 6. SEO / GEO Strategy (summary)

**Thesis:** portals own listing queries; the winnable ground is Utah program queries, townhome education, process/fear queries with a Utah modifier, and Ogden/Hill AFB local content — currently held by thin local blogs. 45% of buyers now use AI in their search (43% for payment estimates), so content is structured for extraction: answer-first paragraphs, precise dated statistics, quotable self-contained sentences, FAQ blocks (Princeton GEO study: quotes/stats/citations = +28–41% generative visibility). **Deliberate omissions:** no llms.txt (no engine uses it), no self-serving review stars in schema (ineligible since 2019), no FAQ-rich-result expectations (restricted 2023 — the markup is for AI extraction). Landing page ships a validated 6-entity JSON-LD graph (MortgageBroker w/ NMLS identifier, Person, WebPage, WebSite, BreadcrumbList, FAQPage mirroring visible FAQs verbatim) + canonical + OG/Twitter tags. Build targets: `summithomeloans.com/communities/[slug]/` + `/guides/` hub; Article+FAQPage+Breadcrumb JSON-LD per article (template in `site-seo-geo-optimization-review.md`); VideoObject + full transcripts on per-video watch pages; robots.txt allowing AI crawlers; sitemap w/ honest lastmod; Search Console AND Bing (ChatGPT browses via Bing). Maintenance: rates 2–3×/wk, SB240 monthly, articles quarterly, taxes annually, monthly AI-citation audit.

---

# 7. Current Status & Open Items

**Done and verified:** all pages render error-free at 390px and desktop; wizard tested end-to-end on VA/conventional/FHA/sub-580 paths; audit's critical fixes + 12 quick wins applied (calculator↔config sync, all dead links resolved, AA contrast, focus states, aria-live wizard, admin noindex, lead webhook + GA4 event stubs).

**Needs a human before launch (in priority order):**
1. Replace every `[bracket]` placeholder: community name/city, builder, listing agent (name, license #, phone), street address, sameAs URLs (GBP, Facebook, YouTube, LinkedIn), taxDistrict. *Recommend a deploy gate that fails on any remaining `[` in rendered output.*
2. Real assets into `assets/`: community-aerial.jpg (have the drone shot), video-common-misconceptions.jpg (have the still), 3 plan photos, agent headshot, self-hosted copy of Dillan's headshot, og-image crops. Budgets: hero ≤150KB AVIF, cards ≤60KB.
3. Real, dated, permissioned Google reviews into the reviews section (currently bracketed placeholders — must not ship as-is).
4. `/terms` page populated from the live pricing-config offer; hook the footnote links.
5. Deploy config: `window.LEAD_WEBHOOK_URL` (CRM endpoint), GA4 (`gtag`) snippet + events for wizard steps/tel-taps/tour, dynamic QR with `utm_medium=qr-code` verified in GA4 Realtime **before the sign prints**, DNI call tracking preserving the canonical number, admin page behind auth.
6. Tour provider: NterNow recommended (~$80/property/mo; ID scan + selfie + SMS 2FA + one-time codes; Utah reference: Visionary Homes). The "Start my tour" button currently shows an honest interim fallback — replace with the provider widget at go-live.
7. Compliance counsel sign-off on /terms, incentive framing, and the disclosure blocks (all drafting followed cited rules but is not legal advice).
8. Verify at launch: SB240 funding + remaining slots, UHC Weber County limits, community's platting (fee-simple/PUD vs condo — determines VA readiness), HOA master-policy structure (HO-3 vs HO-6 insurance default), certified tax rate for the actual tax district.

**Known deferred enhancements (agreed, not yet built):** VA disability-exemption question in the wizard; "skip — show me a typical example" path on the income step; sub-580 soft lead capture; Spanish toggle; vertical hero video; /guides/ hub page; email nurture sequence; watch pages for the 7-video financing track (scripts not yet written).

---

# 8. Guidance for the Reviewing AI

**You are being asked to:** critique and refine visual design, layout, hierarchy, copy tone, and conversion flow; propose improvements to the wizard UX and mobile experience; identify anything inconsistent, unclear, or off-brand; and help finalize toward launch.

**Preserve (these survived a hostile audit as strengths):** the qualify-before-quote wizard and its sub-580 no-quote branch; disclosure blocks adjacent to every payment; stale-rate suppression; full-cost payment math; honest-broker voice (downsides stated, renting allowed to win); role separation between lender and agent; the schema graph; single-file/no-third-party performance posture; the sticky action bar.

**Do not:** introduce teaser payments/rates without the disclosure set; soften "may qualify" to anything stronger; add an affiliated-business disclosure; move compliance text below 4.5:1 contrast or into tooltips; pre-fill "our rate" into calculator inputs; add third-party scripts above the fold; use "Equal Housing Lender"; remove verified-date stamps; or have Summit's pages give advice on offer price/value (licensed activity).

**Open questions worth your judgment:** hero A/B (payment-promise-first vs. rent-comparison-first); whether the guides section belongs above the FAQ; incentive tile ordering; whether the DPA banner earns its own section vs. merging into the wizard result; photography art direction for the demographic; micro-interaction polish (payment count-up, wizard progress animation); and anything our audit missed — fresh eyes are the point.

*Prepared July 23, 2026. Companion files listed in §2 contain full detail on every summary made here.*
