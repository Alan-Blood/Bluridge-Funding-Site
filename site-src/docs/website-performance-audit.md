# High-Performance Website Audit — Summit Community Site Template
**Auditor role:** conversion strategist + technical SEO + design director · **Date:** July 23, 2026
**Site:** landing-page-prototype.html, 3 calculators, admin-pricing.html, pricing-config.json, 13 articles, assistance-page copy
**Business:** Utah mortgage broker (Summit Home Loans) hosting a preferred-lender landing site for a new Weber County townhome community
**Primary conversion:** call/text to Dillan · wizard lead capture · self-tour booking
**Target customer:** 28–40 first-time buyers (couples, single women), renters, ~100% mobile via QR scan
**Top 5 phrases:** utah $20,000 first time home buyer grant · down payment assistance weber county · new townhomes ogden utah · what credit score to buy a house utah · rent vs buy ogden
**Constraints:** Reg Z/Reg N/Utah 61-2c advertising rules; navy/gold sign branding; no real-estate-licensed activity by the lender

*Context caveat: this is a pre-launch prototype audited as code — real-world CWV, crawl behavior, and SERP CTR can't be measured until it's hosted. Those items are flagged with the test that resolves them.*

---

## 1. Scorecard

| # | Area | Score | One-line justification |
|---|---|---|---|
| 1 | SEO | 7/10 | Landing page fully optimized; **calculator pages have zero meta/canonical/schema** and articles aren't linked with real URLs yet |
| 2 | GEO | 8/10 | Answer-first content + valid schema graph is genuinely strong; loses points for facts split across files that already disagree (see #5 below) |
| 3 | Click-through | 6/10 | Good hero and CTAs, but **12 dead `href="#"` links** on the landing page are broken promises to the exact visitor you paid a sign to capture |
| 4 | Speed/load | 8/10 | Single-file, no third-party JS, system fonts — excellent baseline; aerial `<img>` lacks width/height (CLS) and hero bg image is unoptimized-by-default risk |
| 5 | Design coherence | 7/10 | Consistent system across 4 pages, but **primary CTA text fails contrast (2.66:1)** and hint text fails AA (3.63:1) — measured, not opinion |
| 6 | Imagery | 4/10 | Two real assets slotted; everything else placeholder gradients — the weakest area and the single biggest conversion lever remaining |
| 7 | Trust | 7/10 | NMLS everywhere, honest math, EHO — but reviews are literal placeholders and no license-verification link on calculators |
| 8 | Conversion | 7/10 | Wizard flow is strong; lead capture is console.log-only, no GA4 events implemented, sub-580 path is the only wizard branch without a soft capture |
| 9 | Content/voice | 8/10 | Articles are specific and human; a few passages hedge or over-promise (quoted below); disclaimer text has drifted across the 4 HTML files |
| 10 | Anything else | 6/10 | **Calculators no longer match the landing page** (price/down-payment basis changed in v2 and wasn't back-ported); admin page has no noindex |

---

## 2. Top 10 Fixes by Impact-to-Effort

| # | Fix | Severity | Effort | Expected effect |
|---|---|---|---|---|
| 1 | **Sync the three calculators to the pricing config** (price $389,900→$389,000; down 5%→3%; feed rates from pricing-config.json like the landing page does) | Critical | 3–4 h | Kills the credibility bug where the wizard says $2,956/mo and the buydown calculator says a different number for "the same home"; one source of truth going forward |
| 2 | **Resolve all 12 dead `#` links** — build /terms, /community, /videos stubs or point at the real targets; remove links that can't resolve at launch | Critical | 2–3 h | Every dead link is an abandoned session on mobile; also an SEO crawl-quality signal |
| 3 | **Fix CTA contrast:** white-on-gold = 2.66:1 (fails AA). Change CTA text to navy #1B3A5C on gold (7+:1) or darken gold to ≥ #A97608 with white text (3.98:1, passes large-text only — prefer navy text) | High | 1 h | Accessibility compliance + measurably better tap-through for low-vision and bright-sunlight users (QR users are literally standing in sunlight) |
| 4 | **Bump hint/disclaimer text color** from #7b8894 to ≥ #5d6b78 (4.5:1) at sizes under 18px | High | 0.5 h | The compliance text must be readable to count as "clear and conspicuous" — this is a Reg Z exposure, not just a11y |
| 5 | **Wire lead capture + GA4 for real:** POST to CRM webhook, generate_lead / wizard-step / tel-tap events, UTM hidden fields | Critical (launch-blocking) | 4–6 h | Without it, zero conversions are countable; the entire sign spend is unmeasurable |
| 6 | **Real photography** into the six placeholder slots (3 plan cards, hero already slotted, video thumbs, agent headshot) | High | Photo shoot + 2 h | Imagery is the lowest-scoring area; plan-card photos are the most-viewed unbuilt element on the page |
| 7 | **Meta/canonical/schema on the 3 calculator pages** (unique titles targeting "buydown calculator", "rent vs own calculator utah", "utah down payment assistance calculator") | High | 2 h | Three indexable tools currently invisible to search; the rent-vs-own query is winnable |
| 8 | **Sub-580 wizard branch: add soft capture** ("text me a credit game-plan checklist") instead of call-only | Medium | 1 h | Recovers the segment least likely to cold-call and most likely to convert in 6 months |
| 9 | **`<meta name="robots" content="noindex,nofollow">` on admin-pricing.html + auth note** | High | 10 min | Prevents the internal pricing tool from ever being crawled/shared |
| 10 | **Add width/height to the aerial `<img>`** and preload the hero image; serve AVIF/WebP at ≤150KB | Medium | 1 h | Protects LCP/CLS on the one page that must load in 2 s on a sidewalk |

---

## 3. Full Findings by Area

### 3.1 SEO
- **(a)** Landing page title/meta/canonical/OG/schema: complete and query-aligned. Calculator pages: `<title>` only ("Financing Options Calculator — Summit Home Loans" etc.), **no meta description, no canonical, no OG, no schema** on any of the three. Articles reference each other with prose but no URLs exist yet; the guides tiles on the landing page all point to `#`. **(b)** High. **(c)** Per fix #7; article URLs per the site-review doc's /guides/ structure; replace guide-tile hrefs with real slugs.
- **(a)** H1 discipline is correct on the landing page ("Your First Home Could Be a Brand-New Townhome" — states a conclusion). Calculator H1s are labels ("Compare Your Financing Options") — serviceable, but "See Which Buydown Saves You More" would state the conclusion. **(b)** Low. **(c)** Optional rewrite at meta pass.
- **(a)** Internal linking: landing → calculators works (relative hrefs); calculators → landing **does not exist** — all three tools are dead ends back to the community page except the phone number. **(b)** Medium. **(c)** Add a slim header link "← [Community Name] townhomes" on each calculator.
- **(a)** Image SEO: the aerial has strong alt text; video thumbs are CSS backgrounds (invisible to image search); plan-card "PLAN PHOTO" divs have no img/alt at all. **(b)** Medium. **(c)** When real photos land, use `<img>` with descriptive alts ("The Birch 3-bedroom townhome floor plan, 1,680 sq ft").

### 3.2 GEO
- **(a)** Tested 5 realistic AI questions against the content: "How much down payment assistance can I get in Weber County?" → article 6's opening paragraph is directly extractable (strong). "What's the monthly cost of a $389k townhome in Ogden including HOA?" → article 7's table is exactly the citable format (strong). "Is the $20k Utah grant still available?" → landing FAQ + article 1 answer it with the funds-limited caveat (strong). "Rent or buy in Ogden?" → article 8 answers with a table (strong). "Which lender should I use for a new townhome near Hill AFB?" → **no page directly positions Summit for this commercial query**; the Hill AFB article is educational only. **(b)** Medium. **(c)** Add one paragraph + FAQ item to article 5 naming Summit's VA process concretely (same-day COE pull, builder-incentive handling on VA).
- **(a)** Fact drift across files is the top GEO risk: the calculators still say $389,900/5% down while the landing page and articles say $389,000/3% — an AI reading multiple pages meets contradicting numbers for the same community. **(b)** High. **(c)** Fix #1; make pricing-config the single source for every consumer surface.
- **(a)** Freshness: "verified July 2026" stamps everywhere (good); but they're hand-typed strings — nothing forces them to update. **(b)** Medium. **(c)** Render dates from pricing-config/meta at build; the quarterly sweep then actually moves them.
- **(a)** Schema: the JSON-LD graph parses and matches visible content; no overstatement found. `sameAs` array contains bracket placeholders that would ship as literal junk if forgotten. **(b)** Medium. **(c)** Build-time check: fail the deploy if any `[` remains in JSON-LD.

### 3.3 Click-through
- **(a)** Dead links, counted: **12 `href="#"` on the landing page** (tour start, community info, agent contact, six guide tiles, reviews link, privacy policy, townhome-vs-house FAQ link) and 1 on the buydown calculator (privacy policy). The worst is **"Start my tour →" firing a JS alert** — the sign promises instant access and the button shrugs. **(b)** Critical. **(c)** Fix #2; tour button must link the real NterNow flow or be removed until it can.
- **(a)** Title/meta rewrites for the most important pages: Landing — current title is solid; meta could front-load the payment promise: *"Scan the sign? See your real monthly payment in 60 seconds — taxes, HOA and insurance included. New townhomes from the $300s, up to $15,000 builder incentive."* Rent-vs-own calc — *"Rent vs. Own Calculator (Ogden, Utah) | The Honest Math — Summit Home Loans"*. Buydown calc — *"Should Your $15K Buy Down the Rate? Compare 3 Strategies | Summit Home Loans"*. DPA calc — *"Utah Down Payment Assistance Calculator — See Your Cash to Close | Summit Home Loans"*. **(b)** High. **(c)** Apply with fix #7.
- **(a)** Hero 3-second test: passes — payment promise, price point, and two CTAs are all in the first screen at 375px. The sticky bottom bar keeps the next step visible everywhere. One competition issue: the hero shows *two* CTAs plus the header shows *two more* (Tour Now, Call/Text) — four choices in the first viewport. **(b)** Low-medium. **(c)** Drop the header "Tour Now" ghost button on mobile (it's already hidden <560px — extend to <760px).

### 3.4 Speed and load
- **(a)** Render path: single HTML file, inline CSS, system fonts, no third-party JS, wizard renders synchronously — excellent. Risks: hero CSS background image can't be `loading` controlled and isn't preloaded; the aerial `<img>` has no width/height (CLS when it lands); JSON-LD + CSS put ~30KB in head (fine). Heaviest-assets list is moot until real images exist — set budgets now: hero ≤150KB AVIF, plan cards ≤60KB each, thumbs ≤25KB. **(b)** Medium. **(c)** `<link rel="preload" as="image">` for the hero; width/height attributes; enforce budgets in the build.
- **(a)** Mobile at 375–390px: verified via screenshots through the whole wizard; tap targets ≥52px in the wizard; sticky bar 15px padding — passes. The two hero CTAs wrap to stacked buttons correctly. **(b)** Pass. **(c)** Re-test with PageSpeed Insights field data 28 days post-launch — the only real CWV answer.

### 3.5 Design coherence (measured)
- **(a)** **Contrast failures:** white text on gold #C9962E CTAs = **2.66:1** (AA requires 4.5:1 normal / 3:1 large — fails both at 14–16px). Hint/disclaimer text #7b8894 on white = **3.63:1** at 10.5–12px (fails 4.5:1). On the soft background it drops to 3.34:1. Navy-surface text all passes (7.6+:1). **(b)** High — and the failing text includes compliance disclosures. **(c)** Fixes #3 and #4. Note: focus states exist on inputs but **not on .opt wizard buttons or .cta buttons** — add `:focus-visible` outlines.
- **(a)** Consistency: the four consumer pages share tokens and components well; mild monotony risk — every section is card-on-gray; the DPA banner and verdict bars are the only rhythm breaks. **(b)** Low. **(c)** Real photography will fix this without new CSS.
- **(a)** Hierarchy: correct on landing and calculators (payment figures dominate). On the buydown calculator the three scenario cards compete equally — intentional for comparison, acceptable.

### 3.6 Imagery
- **(a)** Current state: 1 real headshot (hotlinked — **fragile dependency on summithomeloans.com's WordPress path**; if they reorganize media, it 404s), 2 slotted-but-absent assets, ~8 placeholder gradients. No image on the page today would survive the "does it earn its place" test because they're placeholders. **(b)** High (it's the lowest score on the card). **(c)** Fix #6; self-host the headshot copy; shot list: golden-hour aerial (have), 3 plan exteriors/interiors, kitchen detail, one lifestyle shot matching the demographic, agent headshot.
- **(a)** Truthfulness: the aerial shows the actual community under construction — authentic and appropriate. No image implies anything unsubstantiated. **(b)** Pass.

### 3.7 Trust
- **(a)** Inventory — present: NMLS (company + LO) on every page and in schema, nmlsconsumeraccess link, EHO logo, itemized honest payments, "you can use any lender" statement, verified-date stamps, real headshot. Gaps: **review section is bracketed placeholder text** (shipping it would be worse than omitting it), no review count/link target, calculators' footers lack the nmlsconsumeraccess hyperlink present on the landing page (text only in some), About/team depth lives off-site. **(b)** High for reviews (they're visibly fake right now). **(c)** Pull 3 real, dated, permissioned reviews pre-launch or hide the section behind a build flag.
- **(a)** Claims audit: "5-star rated on Google" — **unsubstantiated in-repo**; verify the actual profile rating and link it, or soften to "see our Google reviews." "Zero theft/incidents" (NterNow/Visionary) appears only in internal docs — fine. "$44,000 of assistance" style stacking claims — substantiated with program math and caveats. "Own for less than you rent" — implemented as a question ("Could you…?") with an honest calculator behind it — defensible. **(b)** Medium. **(c)** One-line verification task on the Google rating before print.

### 3.8 Conversion
- **(a)** Primary path mapped: QR scan → hero (1) → wizard 4 steps (2–5) → result → tap call or lead form (6) — six interactions to conversion, each optional-skippable via the sticky bar's Call button (1 tap from anywhere). Friction points: income/cash questions have no "prefer not to say" path (plausible abandonment for privacy-sensitive users — the exact single-female-buyer segment research flags); lead form has no inline validation until submit; **nothing after submit actually happens** (console.log). **(b)** Critical for the last item (fix #5); medium for the skip path. **(c)** Add "skip — show me a typical example" on step 2 that uses defaults; wire the webhook.
- **(a)** Objection handling vs top-5 FTB objections: "I can't afford the down payment" → answered (DPA everywhere). "My credit isn't good enough" → answered (wizard + FAQ). "Student loans disqualify me" → answered (FAQ + article). "Is a townhome a real investment?" → answered honestly. "Am I getting steered to this lender?" → answered ("free to use any lender"). All five covered — this is genuinely complete. **(b)** Pass.
- **(a)** Measurement: GA4 events, UTM capture, call tracking are **documented but not implemented in code**. **(b)** Critical, launch-blocking. **(c)** Fix #5.

### 3.9 Content quality and voice
- **(a)** Five weakest passages, with rewrites: ① Landing tour hint "Touring is subject to a brief tour agreement" → *"You'll sign a short tour agreement in the app — takes 30 seconds."* ② Buydown calc tag "Incentive lowers your cash to close (or funds upgrades)" — parenthetical hedge → *"Keep your cash: incentive pays closing costs or upgrades."* ③ Article 2's "You do not need a six-figure income to buy in northern Utah; you need the right price point, the right loan, and honest math." — the triplet is template-cadence → *"You don't need six figures. You need the right price, the right loan, and math nobody's spinning."* ④ Reviews placeholders (not copy at all — see 3.7). ⑤ Landing FAQ "It's how hundreds of builders let buyers tour on their own schedule." — unverifiable-sounding even though true → *"the same system used by major builders nationwide."* **(b)** Low-medium. **(c)** As written.
- **(a)** Disclaimer drift: the four HTML files carry near-identical but hand-copied disclosure paragraphs that have already diverged (the landing page's trigger text now includes config assumptions and as-of dates; the calculators' versions don't). **(b)** High — divergent compliance text is how one page ends up non-compliant after an edit. **(c)** Single shared disclosure snippet injected at build into all four files.
- **(a)** Reading level: articles scan well (tables, short grafs); article 12 runs long per item but the format carries it. **(b)** Pass.

### 3.10 Anything else
- **(a)** **Calculator/landing config split** — the deepest structural issue, worth restating: only the landing page reads pricing-config.json; the three calculators hardcode rates/prices/taxes. Every future rate update will silently un-sync them. **(b)** Critical. **(c)** Fix #1.
- **(a)** admin-pricing.html: no noindex meta, no auth, and it's sitting in the same folder as consumer files. **(b)** High. **(c)** Fix #9 + move to a protected path at deploy.
- **(a)** Demo ribbon and bracket placeholders ([Community Name], [Listing Agent Name], [agent phone], sameAs brackets) must all be replaced; a shipped bracket is a trust-killer. **(b)** High at launch. **(c)** Build-time grep gate: fail deploy on `[` in rendered HTML/JSON-LD outside code comments.
- **(a)** The rent-vs-own calculator's `equityAt(0)` call executes before the loop initializes correctly (series point 0 computed with pre-loop `bal` — works, but fragile ordering that a refactor could break silently). **(b)** Low. **(c)** Compute point 0 explicitly as `{m:0, rentCum:0, ownNet: ctc}`.
- **(a)** Accessibility beyond contrast: wizard progress dots have no aria/live announcement; scenario/result updates aren't announced to screen readers; `details/summary` FAQ is good. **(b)** Medium. **(c)** `aria-live="polite"` on the wizard body; `aria-label="Step 2 of 4"` on the dots.

---

## 4. Quick Wins (< 30 minutes each)
1. Meta noindex on admin-pricing.html.
2. Hint text color #7b8894 → #5d6b78 (one CSS variable).
3. CTA text white → navy on gold (one CSS rule).
4. Width/height on the aerial img.
5. Hide header "Tour Now" ghost button under 760px.
6. Self-host Dillan's headshot instead of hotlinking WordPress.
7. Point the buydown calculator's privacy-policy `#` at the real policy URL (or remove until it exists).
8. "5-star rated" → verify Google profile and link it, or change to "See our Google reviews."
9. `:focus-visible` outline rule for .opt/.cta/.btn.
10. Back-link header on each calculator to the community page.
11. Add `aria-label` step announcements to wizard dots.
12. rent-vs-own `equityAt(0)` ordering fix.

## 5. What Is Already Strong (don't break these in revisions)
The wizard's qualify-before-quote flow and its sub-580 no-quote branch; the trigger-term disclosure blocks with computed APR sitting directly beneath every payment; the stale-rate suppression tied to the pricing config; honest full-PITI+HOA math everywhere (the differentiation strategy itself); the answer-first article structure with dated, sourced, county-level numbers; the valid six-entity schema graph with no self-serving stars; single-file/no-third-party performance posture; the sticky Payment/Tour/Call bar; and the role-separation language that keeps the lender on the right side of Utah's real-estate licensing line.
