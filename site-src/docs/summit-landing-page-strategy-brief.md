# Summit Home Loans — Preferred Lender Community Landing Page
## Strategy & Design Brief (Reusable Template Edition)

**Prepared for:** Alan / Summit Home Loans (NMLS #1790749) · Dillan Lewis (NMLS #1337516)
**Date:** July 23, 2026
**Scope:** A reusable, co-branded landing site template for townhome developments where Summit Home Loans is the exclusive preferred lender. Sign QR code → mobile landing page → lead capture, payment tools, self-tour access, and conversion.

---

# 1. Executive Summary

The sign promises three things: "Scan to see your monthly payment," "Zero down payment options," and "You could own for less than you rent." The site's single most important job is to **deliver on that promise within 5 seconds of the scan** — a mobile page that shows a real monthly payment fast, then converts that curiosity into a lead (form fill, call/text to Dillan, or a self-guided tour booking).

Key strategic conclusions from the research:

1. **Payment-first beats rate-first.** The best Utah competitor pages (Ivory Homes, Momentum×Ivory, Lennar) lead with a monthly payment number, not a rate. Your sign already does this — the site must pay it off immediately with an interactive "see YOUR payment" experience, not a generic calculator buried on a subpage.
2. **The rent-vs-own module is genuine white space.** None of the surveyed builder/lender pages had one, yet townhome buyers skew renter-converts and your sign's tagline is literally "Own for less than you rent." This should be the signature interactive element of the site.
3. **DPA content is a conversion weapon AND an SEO/GEO moat.** Utah's $20K new-construction first-time buyer program (SB 240) is nearly depleted (~194 slots as of July 2026) — a real, honest urgency driver. A living, county-aware DPA eligibility guide is content almost no competitor maintains well, and it's exactly the kind of stat-rich, citable content AI engines quote.
4. **Self-tour access: recommend NterNow.** Builder-native, instant access (no scheduling), and its verification stack (ID scan + selfie match + background check + SMS 2FA) exactly matches your "enter information, dual authentication, get a code" spec. Proven in Utah (Visionary Homes, zero incidents). UTour (Zonda) is the strong alternative if scheduled multi-home tours matter more.
5. **Reusability = a template with a content config.** One codebase/design system; each new development gets its own subdomain or path with swapped-in community data (name, city, prices, site plan, videos, agent, DPA programs that apply at that price point/city). Details in §9.
6. **Compliance is a design feature, not a footer afterthought.** Preferred-lender incentive pages draw RESPA scrutiny (see the D.R. Horton/DHI litigation). The template needs a dedicated terms/disclosure page pattern baked in from day one.

---

# 2. Goals, Audience & Conversion Model

## 2.1 Goals (in priority order)
1. **Lead generation for Summit** — pre-qualification starts, payment-scenario requests, calls/texts to Dillan.
2. **Property conversion** — self-tour bookings and agent showings that move units.
3. **Trust & education** — DPA/financing education that positions Summit as the obvious lender ("hometown service, wholesale pricing").
4. **Reusability** — a template that spins up for the next development in days, not weeks.

## 2.2 Audience personas
- **The Renter-Converter (primary).** 25–40, currently renting along the Wasatch Front at $1,600–$2,200/mo. Doesn't believe they can buy; assumes they need 20% down. Trigger message: "Own for less than you rent" + "Zero down options" + "$20K state assistance for new construction."
- **The Payment Shopper.** Knows they can buy; scanning signs to compare payments across communities. Needs: instant payment number, incentive comparison, rate-buydown explanation.
- **The Drive-By Tourer.** At the curb right now, wants in the door. Needs: self-tour access flow in under 3 minutes, mobile-perfect.
- **The Researcher/Spouse.** Arrives later on desktop via a shared link; watches videos, reads the HOA docs and site plan, checks the agent and reviews. Needs depth, credibility, E-E-A-T signals.

## 2.3 Conversion ladder (offer something at every commitment level)
| Commitment | Offer | CTA copy |
|---|---|---|
| Lowest | Payment calculator result (ungated first result) | "See your monthly payment" |
| Low | Personalized payment scenario w/ DPA applied (gated: name, phone/email) | "Get my exact payment with assistance programs" |
| Medium | Self-guided tour code | "Tour it right now — get a door code" |
| Medium | DPA eligibility check (short quiz) | "Do I qualify for up to $20K? Check in 60 seconds" |
| High | Pre-qualification application | "Get pre-approved today — same-day answers" |
| Direct | Call/text Dillan | "Call or text Dillan: 801-678-5347" (sticky on mobile) |

Benchmarks to plan against: median landing page conversion ≈ 6.6% (Unbounce Q4 2024); real estate ≈ 7.4%; typical mortgage *websites* convert under 2% while dedicated landing pages convert 3–5×. Target: **8–10%** aggregate micro-conversion rate on QR traffic (calculator completion + tour booking + form fill + call taps).

---

# 3. Competitor Survey — What the Best Pages Do (and Miss)

Sites reviewed: Ivory Homes promo pages + Momentum Loans co-branded portal, First Colony Mortgage × Edge Homes and × Fieldstone, Lennar Utah promo pages, DHI Mortgage (D.R. Horton) disclosure model, Coventry Homes townhome community page, McArthur Homes, J Thomas Homes, plus mortgage-landing-page practice literature (BankingBridge, LeadCapture.io, Unbounce).

## 3.1 Patterns worth copying
- **Payment + rate paired on every offer.** Momentum×Ivory pairs "as low as 5.99% with buydown" with "Payment as low as $1,703" on every property card. Lennar tiers it: "1.99% Year 1 / 2.99% Year 2 / 3.99% Years 3–7 (6.557% APR)."
- **Progressive-disclosure quiz before inventory.** Momentum asks timeline → priorities → budget *before* showing homes; contact info comes last. Multi-step forms outperform long single forms; a ~60-second questionnaire filters spam and raises lead quality.
- **Plain-English buydown explainers.** "Ivory Homes covers some of the cost to lower your rate… either temporarily for the first year, or for the life of the loan." Educate inside the funnel.
- **Timeline dropdown as built-in lead scoring.** Lennar's "ASAP → 12+ months" field routes hot leads to humans.
- **Dedicated terms URL.** Ivory's /interest-terms page holds the fine print (740 FICO, 20% down, 60-day close assumptions behind the teaser rate) so promo pages stay clean but compliant.
- **A named, photographed loan officer.** Fieldstone/First Colony humanize the lender with an LO card (photo, phone, apply link). Dillan is your face — use him.
- **Urgency devices with real backing:** dated offer windows, "limited funds available" (true for SB 240!), per-home savings badges.

## 3.2 Gaps you can exploit (your differentiation)
- **No rent-vs-own module anywhere.** Your signature opportunity (§5.3).
- **On-page calculators are rare** — most gate payment info behind quizzes or force a call. Give an instant, honest calculator and win trust.
- **No interactive site plans, thin video, no self-tour on most lender pages.** You're planning all three.
- **DPA content is superficial everywhere.** A maintained, county-aware program guide with current funding status beats every competitor page surveyed.
- **First Colony's co-brand pages keep full site nav and lead with "Apply Now"** — a leaky funnel with a big-commitment first CTA. Do the opposite: stripped nav, soft first CTA.

---

# 4. Site Architecture & Page-by-Page Plan

## 4.1 Structure
A **single long-scroll landing page** as the QR destination, with supporting subpages. Strip global navigation on the landing page (LendingTree/Bankrate isolation pattern); use a slim sticky header: logo lockup, "Call/Text Dillan" button, "Tour Now" button.

```
[community].summithomeloans.com/          ← QR destination (long-scroll landing)
├── /payment                              ← calculator suite (deep-linkable)
├── /assistance                           ← DPA program guide + eligibility quiz
├── /tour                                 ← self-tour access flow (NterNow embed)
├── /community                            ← HOA info, site plan, docs
├── /neighborhood                         ← area guide (schools, commute, amenities)
├── /videos                               ← video library (watch pages, one per video)
├── /agent                                ← listing agent profile
├── /terms                                ← offer terms, rate assumptions, disclosures
└── /faq                                  ← structured Q&A (SEO/GEO workhorse)
```

## 4.2 Landing page — section by section (mobile-first order)

**S1. Hero (the 5-second payoff).**
- Community name + hero photo/video loop of the townhomes.
- Headline mirrors the sign: "See Your Monthly Payment" (message-match between sign and page must be 1:1).
- Live payment teaser: "Own from $X,XXX/mo*" with asterisk → /terms.
- Two CTAs: primary "See my payment" (scrolls to calculator), secondary "Tour it now."
- Trust strip: ★★★★★ Google reviews · NMLS #s · Equal Housing logo.

**S2. Why-now incentive block.**
- Preferred-lender incentive tiles (e.g., "$X toward closing costs," "Rate buydown paid by builder," "Zero-down options," "$20K Utah first-time buyer assistance — limited slots remain").
- Each tile links to plain-English explainer; footnotes to /terms.

**S3. Payment calculator (embedded, instant).** See §5.

**S4. Rent vs. Own comparison (signature module).** See §5.3.

**S5. Self-tour block.** "Tour on your schedule — get a door code in minutes." 3-step visual (Verify ID → Get code → Walk in). Embedded NterNow widget or link to /tour. Reassurance copy on security/verification.

**S6. Video section.** Two tracks side by side: "About the Homes" (agent videos: walkthroughs, floor plans, community) and "About the Money" (Summit videos: financing 101, why buy now, buydown explainer, DPA overview). Facade-loaded YouTube embeds (click-to-play thumbnails) to protect page speed.

**S7. Floor plans & availability.** Cards: plan name, beds/baths, sqft, price, *payment*, status (Available / Under Contract / Quick Move-In). Per-home savings badge where applicable.

**S8. Community & neighborhood teaser.** Site plan thumbnail → /community; 3–4 neighborhood highlights → /neighborhood; HOA dues shown honestly (they affect the payment — include them in the calculator).

**S9. DPA teaser.** "Utah will help you buy this home." 60-second eligibility quiz CTA → /assistance.

**S10. Meet your team.** Dillan card (photo, NMLS #1337516, call/text 801-678-5347, short bio, video intro) + listing agent card (photo, license #, brokerage). Humanizes both sides of the co-brand.

**S11. Reviews/social proof.** Google review excerpts (text, not self-serving star schema), "5-star rated on Google" with link out.

**S12. FAQ accordion.** 6–10 questions (see §7.3).

**S13. Footer/compliance.** Full disclosure block (§8).

**Persistent mobile UI:** sticky bottom bar with three buttons — **Payment · Tour · Call/Text** — visible after the hero. On QR traffic, tel: taps often out-convert form fills; track both.

## 4.3 Supporting pages — key notes
- **/payment**: full calculator suite (§5); shareable results URL ("text yourself this scenario" = phone capture).
- **/assistance**: the DPA guide (§6) + eligibility quiz. This page doubles as your county-level SEO asset.
- **/tour**: NterNow flow + "what to expect" + security explanation + fallback "schedule with the agent instead."
- **/community**: interactive or zoomable site plan (SVG/image with unit status overlay), HOA summary (dues, what they cover, pet/rental policies), downloadable docs (CC&Rs, budget, plat) — gate heavy docs behind email if desired, but keep the summary open.
- **/neighborhood**: original local content (not stock): commute times to real employment centers, schools with district links, groceries/gyms/trails with a map. This is what separates a real location page from a doorway page in Google's eyes.
- **/videos**: one indexed watch page per video (video as the main content, unique title/description, VideoObject schema, full transcript on page). The landing page embeds; the watch pages rank.
- **/agent**: bio, license, brokerage, contact, their listing videos, disclosure of the agency relationship.
- **/terms**: every advertised rate/payment's assumptions (rate, APR, as-of date, FICO/down/loan-type assumptions, "select homes," offer window), preferred-lender incentive conditions, "you are free to use any lender" language.
- **/faq**: full Q&A library; the accordion on the landing page samples from it.

---

# 5. Calculators & Interactive Tools

## 5.1 Design philosophy
Instant, honest, and complete. Include **HOA dues, taxes, and insurance** in every payment shown — competitors' lowball payments erode trust at pre-approval and kill deals later. Show the first result ungated; gate the *personalized* version (with DPA layered in) behind contact info.

## 5.2 Calculator suite
1. **Monthly Payment Calculator (hero tool).** Inputs pre-filled per community: price (dropdown of actual plans), down payment (slider incl. 0%), rate (current, admin-editable, with APR and as-of date), taxes/insurance/HOA auto-filled. Output: total PITI+HOA payment, big and bold.
2. **Rent vs. Own (signature).** See below.
3. **DPA Impact Calculator.** "What does $20K assistance do?" Shows payment/cash-to-close with and without SB 240 + UHC DPA second layered in. Nobody else has this.
4. **Buydown Visualizer.** 2/1 temporary vs. permanent buydown: year-by-year payment table, who pays (builder credit), crossover math.
5. **Cash-to-Close Estimator.** Down payment + closing costs − builder credit − DPA = "you could get in for $X." For renter-converters, cash-to-close fear outranks payment fear.

## 5.3 Rent vs. Own module (make this famous)
- Single input to start: "What do you pay in rent?" slider.
- Output: side-by-side monthly cost, then the deeper story — principal paydown ("$XXX of your payment you keep"), tax considerations (with "consult a tax advisor" caveat), 5-year net cost comparison with conservative, cited appreciation assumptions.
- End state: "Your rent: $1,900. This townhome: $1,84X with the builder buydown — and $410/mo builds YOUR equity." CTA: "Get my exact numbers" (lead gate).
- Every assumption visible and editable; cite sources (Freddie Mac PMMS for rates, county assessor for taxes). Honesty is the differentiator — this tool will be screenshotted and shared.

## 5.4 Build vs. buy
Embed-able mortgage calc widgets exist (BankingBridge, Mortech, etc.) but a **custom-built, community-aware calculator** is strongly recommended: it's the core brand experience, needs HOA/DPA/buydown logic no widget has, must be fast (third-party calc iframes are notorious INP/LCP killers), and is reusable across every future community. Admin panel fields: current rate/APR + date, plan prices, tax rate, insurance estimate, HOA dues, active incentives, DPA programs applicable.

---

# 6. Down Payment Assistance Content (Utah)

This is your highest-value content asset. Structure /assistance as a maintained guide with a **"last verified" date** on every program. Current landscape (verified July 2026 — re-verify before launch):

## 6.1 The headliner: Utah First-Time Homebuyer Assistance Program (SB 240)
- **Up to $20,000** for down payment, closing costs, or permanent rate buydown.
- **New construction only — townhomes explicitly eligible.** Price cap **$450,000**; first-time buyer (no ownership in past 3 years); must use a Utah Housing first mortgage via a participating lender; owner-occupancy within 60 days.
- 0% interest, no monthly payment; repaid at sale/refi (lesser of amount received or 50% of equity gain).
- **URGENT: ~194 slots remaining statewide as of July 2026** (a +$10M legislative top-up was requested Feb 2026, passage unconfirmed). This is a *true* urgency message: "The state's $20K new-construction program is nearly out of funds — check eligibility now."
- Note: only usable if the community's units price under $450K — the template config should auto-show/hide this program by price point.

## 6.2 Utah Housing Corporation (statewide)
- First mortgages: FirstHome (660+ FICO, first-time, lowest rate), Score (620+), FHA/VA execution, Freddie HFA Advantage (680+), NoMI (700+). *HomeAgain currently suspended.*
- DPA seconds: up to **6% of first mortgage (max $27,500)** amortizing at first-rate+1%, or **3.5% deferred** with no monthly payment.
- Income limits ≈ $121K–$167K and price caps ≈ $666K–$779K by county (verify against UHC Form 306 at launch).

## 6.3 Chenoa Fund (CBC Mortgage Agency — Utah-based)
- 3.5% or 5% DPA with FHA first; **600 FICO min, no income limits, no first-time requirement, never runs out of funds.** The safety-net option when SB 240/UHC don't fit. Forgivable variant after 36 on-time payments.

## 6.4 County/city programs (template config selects by community location)
| Program | Amount | Key terms |
|---|---|---|
| Utah County "Loan to Own" | up to $40,000 | ≤80% AMI, $495K cap, 650+ FICO, up to 50% forgiven, townhomes eligible |
| Provo Home Purchase Plus | up to $60,000 | Provo limits, same structure |
| Davis County | up to $50,000 @1% deferred | not first-time-only; funds reopened 7/1/2026 |
| Ogden "Own in Ogden" | $10K–$20K (more for police/fire) | $467K new-construction cap; reopened 7/1/2026 |
| Salt Lake City (CDCU) | cycle-dependent (up to ~$30K cited) | ≤80% AMI, competitive |
| West Valley City | up to $14,999 forgivable | 550+ FICO, ~$387K cap |
| Others (West Jordan, Layton, Clearfield, Tooele, Weber) | $5K–$20K | verify per community |

## 6.5 Low-down first mortgages to feature (Summit's own menu)
Conventional 3% down / 100% gift · FHA 3.5% (580+) · VA 0% · USDA 0% (parts of Utah County qualify) · HomeReady/Home Possible (≤80% AMI, reduced MI) · 1%-down broker programs (e.g., UWM Conventional 1% Down — Summit's broker model can access these; verify current availability).

## 6.6 The eligibility quiz (lead engine)
5 questions: county/city of the community (pre-filled) → owned a home in last 3 years? → household size + rough income → credit range → cash available. Output: "You may qualify for up to $XX,XXX across N programs" + program cards → gate the detailed breakdown behind contact info → route to Dillan with the quiz answers attached (pre-qualified, scored lead).

**Compliance note:** always "may qualify," never "you qualify"; every figure carries a verified-as-of date; program terms link to official sources (UHC, city pages).

---

# 7. SEO & Generative Engine Optimization Plan

## 7.1 Foundations (do these or nothing else matters)
- **Domain strategy:** host communities under summithomeloans.com (path or subdomain) to accrue authority to the main domain — e.g., `summithomeloans.com/communities/[name]` (best for SEO consolidation) or `[name].summithomeloans.com`. Avoid orphan vanity domains unless the builder requires one; if used, canonical/301 strategy back to the main property.
- **Mobile Core Web Vitals on the QR page:** LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at the 75th percentile. Tactics: WebP/AVIF hero with explicit dimensions, facade-loaded YouTube embeds, lazy-load below fold, minimal third-party scripts, self-hosted calculator (no iframe). Test with PageSpeed Insights field data, not just Lighthouse.
- **Google Business Profile hygiene:** Summit's GBP current, categories "Mortgage Broker"/"Loan Officer," services listed (incl. "down payment assistance"), weekly Posts during a community campaign, steady review velocity (~1+/month) with responses. GBP now feeds Google's AI answers directly.
- **NAP consistency:** one canonical name/address/phone everywhere (site, GBP, Yelp, Zillow, NMLS Consumer Access). Use Dynamic Number Insertion for call tracking so the canonical number stays in HTML/schema while visitors see tracking numbers.

## 7.2 Keyword & content targets
- Mortgage-intent (winnable): "down payment assistance utah," "utah $20,000 first time home buyer program," "first time home buyer programs [county]," "zero down mortgage utah," "rent vs buy [city] utah," "2-1 buydown explained."
- Real-estate-intent (long-tail only): "new townhomes [city] utah," "[community name]" branded queries. Don't chase "townhomes for sale utah" head terms — Zillow owns them.
- One primary keyword per page; question-form H2s mirroring People Also Ask.

## 7.3 GEO (AI search) tactics — evidence-based
The Princeton GEO study (the only peer-reviewed evidence) found the winning tactics are **quotations (+41%), statistics (+30%), and cited sources (+28%)** — and that smaller sites benefit most. Applied here:
- **Answer-first structure:** every page answers its core question completely in the first ~200 words.
- **Stat-rich, citable content:** "Utah's SB 240 program offers up to $20,000 toward newly built homes priced under $450,000" — precise, quotable sentences with primary-source links (UHC, CFPB, Freddie Mac). Your DPA guide is a citation magnet by design.
- **FAQ pages with real Q&A** ("How much down payment do I need for a townhome in Utah?" "Can I use down payment assistance on new construction?" "What credit score do I need?" "Do HOA fees count in my mortgage payment?" "Is a 2/1 buydown worth it?"). No FAQ rich results for mortgage sites anymore, but the format aids AI extraction.
- **Freshness signals:** visible "rates as of [date]" and "programs verified [date]"; quarterly refresh cadence. Stale rate content is a liability.
- **Off-site entity building:** YouTube is the #2 most-cited domain in AI Overviews — Summit's video channel is itself a GEO channel. Also: Reddit/local community presence (r/SaltLakeCity homebuying threads — participate helpfully, no spam), local news/PR around the community launch, NMLS/licensing directories, chamber listings.
- **Skip llms.txt** — no major LLM provider uses it (97% of llms.txt files get zero bot requests). Don't let it displace real work.

## 7.4 E-E-A-T for YMYL (mortgage content is held to the highest bar)
- Every financing article bylined by a named LO with photo, NMLS #, and Person schema; author bio pages.
- NMLS numbers linked to NMLS Consumer Access; full licensing page; Equal Housing Lender marks.
- First-hand experience signals: "Summit has closed X Utah new-construction loans," real (permissioned) client scenarios.
- Primary-source citations throughout (HUD, CFPB, UHC, Freddie Mac PMMS).

## 7.5 Schema markup (priority order)
1. `MortgageBroker` (LocalBusiness subtype) — NAP, geo, hours, sameAs. *(No self-serving review stars — ineligible since 2019.)*
2. `Organization` + sameAs (GBP, NMLS, LinkedIn, YouTube, Facebook).
3. `Person` for Dillan and each LO (NMLS as identifier).
4. `VideoObject` on every video watch page (name, description, thumbnail, uploadDate, embedUrl) + full transcripts on-page.
5. `BreadcrumbList` sitewide.
6. `FAQPage` (AI-extraction value only).
7. `MortgageLoan`/`RealEstateListing` — harmless, speculative benefit; add if cheap.

## 7.6 Measurement stack
- **QR codes: dynamic (editable redirect) with UTMs** — `utm_medium=qr-code`, `utm_source=yard-sign|flyer|postcard|model-home`, `utm_campaign=[community]-2026`, `utm_content=[sign-location]`. Verify in GA4 Realtime before printing signs.
- GA4 events: calculator started/completed, rent-vs-own completed, quiz completed, tour booked, form submitted, tel: tap, video plays. Pass UTMs + gclid into CRM hidden fields for closed-loop lead→funded-loan attribution.
- Call tracking via DNI (CallRail-class), canonical number preserved for NAP.
- AI-referral segment in GA4 (referrers: chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com) + monthly manual citation audits ("down payment assistance utah" etc. in each engine).

---

# 8. Compliance & Disclosures (bake into the template)

*This section is planning guidance, not legal advice — have your compliance counsel review before launch.*

- **Rate/payment advertising (Reg Z):** every advertised rate shows APR, as-of date, and assumptions (FICO, down payment, loan type, term) — housed on /terms, footnoted everywhere. Every payment figure states whether taxes/insurance/HOA are included (yours should include them — say so proudly).
- **NMLS display:** company #1790749 and the featured LO's # (Dillan #1337516) on all pages and ads (the sign already does this correctly); link to NMLS Consumer Access; add a state licensing list (currently missing from summithomeloans.com — fix there too).
- **Preferred-lender incentive framing (RESPA):** incentive presented as a builder/seller concession available when financing through the preferred lender; explicit "You are free to use any lender; incentives may differ" language (mirror DHI's all-caps consumer-choice pattern). If ANY ownership affiliation exists between builder/agent/Summit, publish a CFPB Appendix D-format Affiliated Business Arrangement disclosure page and obtain signed acknowledgments in the lead flow. The D.R. Horton RICO litigation shows how much scrutiny steering draws — over-disclose.
- **Equal Housing:** logo in footer + on lead forms; fair-housing-neutral imagery and copy.
- **DPA claims:** "may qualify," verified-as-of dates, official program links; never guarantee funding availability.
- **Self-tour flow:** clear privacy notice on ID collection (NterNow handles verification data — link their privacy policy), tour agreement/liability acknowledgment in booking, fair-housing-consistent screening criteria.
- **Testimonials:** real, dated, permissioned; no compensation without disclosure.
- **Privacy/GLBA:** privacy policy covering lead data; SMS opt-in language (TCPA) on every form with a phone field ("By submitting, you agree Summit Home Loans may call/text… reply STOP…").

---

# 9. Reusable Template Architecture

## 9.1 Concept: one design system + per-community config
Every community site is generated from a single template driven by a config (JSON/CMS collection):

```
community: name, city, county, tagline, hero media
inventory: plans[] {name, beds, baths, sqft, price, status, savings}
financials: tax rate, insurance est., HOA dues, current rate/APR + date
incentives: active offers[], terms text
dpa: auto-selected by county/city/price (from a maintained program database)
people: summit LO (default Dillan), listing agent {name, license, brokerage, photo, videos[]}
tour: NterNow property IDs / widget config
docs: site plan asset, HOA docs[], plat
videos: summit financing set (shared library) + agent property set (per community)
seo: title/description templates, schema variables, UTM campaign name
```

Key implication: **Summit's financing videos, calculator engine, DPA database, FAQ library, and compliance blocks are built once and shared**; only community data, agent content, and property media change per project. The DPA program database (amounts, caps, funding status, verified dates) is maintained centrally and every live community site updates automatically.

## 9.2 Recommended stack (guidance for your developer)
- **Static-first framework** (Next.js/Astro) + headless CMS (Sanity/Payload/Webflow if non-dev editing matters) → fast CWV, easy multi-site generation.
- Custom calculator as a shared component (no third-party iframes).
- NterNow widget/iFrame embed per community; leads webhooked to CRM.
- CRM: whatever Summit runs (pipe everything there with UTM + quiz data); Zapier/Make as glue if needed.
- Hosting: Vercel/Netlify/Cloudflare Pages; each community a path or subdomain off summithomeloans.com.

## 9.3 Launch checklist per new community (target: < 1 week)
1. Fill config (community, inventory, financials, agent). 2. Auto-select DPA programs by location/price; verify funding status. 3. Load agent videos + site plan + HOA docs. 4. Generate /terms with current offer. 5. Create dynamic QR (UTM'd) → order sign. 6. Set up NterNow property + test the full tour flow. 7. GA4 events + call tracking check. 8. Compliance review sign-off. 9. GBP post + YouTube playlist + launch PR.

---

# 10. Self-Tour Access — Recommendation

**Primary recommendation: NterNow** (~$80/property/month, volume discounts).
- Matches your spec exactly: enter info → identity verification (government ID scan + selfie/facial match + background check) → SMS two-factor → one-time expiring door code, valid for a single property.
- Builder-native (175+ builders incl. Century Communities, KB Home); **proven in Utah** — Visionary Homes (Logan) runs it statewide and reports zero theft/incidents.
- On-demand model: a drive-by prospect gets in within minutes (no scheduling friction) — pairs perfectly with the sign/QR use case; ~25% of tours happen outside staffed hours.
- Embeds via website widget or iFrame; instant lead alerts + CRM integration (every tourer is a captured, ID-verified lead).

**Alternative: UTour (Zonda)** if you prefer scheduled tours, multi-home codes (up to 6 homes on one code — useful for touring several plans), alarm auto-disarm/re-arm, and Salesforce/HubSpot integration. Quote-based pricing; heavier enterprise skew.

**Not recommended:** Rently/Tour24/ShowingHero — rental-industry platforms; workflows and lead data flow to property-management systems, not homebuilder CRMs.

**Operational best practices:** one-time time-bound codes; cellular/Z-Wave locks (not WiFi-only) on vacant units; builder-controlled hours (~8am–8pm); real-time entry alerts + audit logs (insurers want these); pre/post-tour condition checks; remove valuables from models; notify the HOA in occupied phases; signed tour agreement in the booking flow.

---

# 11. Video Content Plan

**Summit's financing track (shared library — shoot once, reuse everywhere):**
1. "Why buy now" — market context, cost of waiting (60–90s)
2. "You could own for less than you rent" — the rent-vs-own story (60s)
3. "Zero down and low down options explained" (90s)
4. "Utah's $20K new-construction program" — SB 240 explainer (60s, update as funding changes)
5. "What is a 2/1 buydown?" (60s)
6. "From pre-approval to keys: what to expect with Summit" (90s)
7. Dillan intro: "Hometown service, wholesale pricing" (30s)

**Agent's property track (per community):** community walkthrough, per-plan model tours, amenity/HOA overview, neighborhood drive-around.

**Production/SEO notes:** host on YouTube (branded channel; YouTube itself is a top AI-citation source); embed via facade loading; one watch page per video with VideoObject schema + full transcript; timestamps in YouTube descriptions; vertical cuts for Shorts/Reels retargeting. Keep rate-sensitive claims out of evergreen videos (put numbers on the page, not in the video, so videos don't go stale/non-compliant).

---

# 12. Design Direction

**Brand:** match the sign. Deep navy (≈ #1A3A5F) primary, warm gold (≈ #C9962E) accents, white space, mountain-peak logo motif. The handwritten-script accent ("You could own for less than you rent") reserved for the rent-vs-own module headline — it becomes the campaign signature.

**Principles:**
- Mobile-first to a fault — design the QR scan experience at 375px width before any desktop layout.
- Numbers are the visual heroes: payment figures in display type, everything else supporting.
- One idea per screen-height on mobile; generous tap targets (≥48px); thumb-zone CTAs.
- Photography: real community + real people (Dillan, the agent, real buyers with permission) over stock. Real photos are also a local-SEO and E-E-A-T signal.
- Trust chrome everywhere: reviews strip, NMLS, Equal Housing, verified-date stamps on data.
- Accessibility: WCAG AA contrast (navy/gold on white passes; check gold-on-navy), form labels, captioned videos.

---

# 13. Phased Roadmap

**Phase 1 — Core funnel (launch-blocking):** landing page (S1–S13), payment calculator + rent-vs-own, lead forms → CRM, Dillan/agent cards, /terms compliance page, dynamic QR + GA4/call tracking, NterNow pilot on one model home.
**Phase 2 — Content moat (weeks 2–6):** /assistance guide + eligibility quiz, DPA impact calculator + buydown visualizer, /neighborhood + /community pages, video watch pages + transcripts, FAQ library, schema rollout.
**Phase 3 — Scale & optimize (ongoing):** template/config system for community #2, A/B tests (hero payment vs. rent-vs-own lead; gated vs. ungated calculator depth), retargeting audiences from video viewers/calculator users, quarterly DPA verification cadence, AI-citation monitoring, review-generation program.

---

# 14. Open Items / Decisions Needed
1. Confirm NterNow vs. UTour (request demos/quotes from both; ask NterNow about the Visionary Homes reference).
2. Domain pattern: path vs. subdomain vs. builder-required vanity domain.
3. Any ownership affiliation between Summit, the builder, or the listing agent? (Determines whether the RESPA ABA disclosure page + signed acknowledgment flow is required.)
4. CRM confirmation and lead-routing rules (who gets the lead, SLA for callback — speed-to-lead is the #1 conversion factor post-capture).
5. Compliance counsel review of /terms template and incentive framing before the first sign goes up.
6. Verify SB 240 remaining funding + the pending $10M appropriation before making it a headline urgency message.

---

# Appendix: Key Sources

**Summit Home Loans:** [summithomeloans.com](https://summithomeloans.com/) · [About](https://summithomeloans.com/about-us/) · [Dillan Lewis](https://summithomeloans.com/team/dillan-lewis/) · [Services](https://summithomeloans.com/services/)
**Competitors:** [Ivory Homes promo](https://ivoryhomes.com/sizzling-deals-new) · [Ivory terms page](https://ivoryhomes.com/interest-terms) · [Momentum×Ivory portal](https://www.momentumloans.com/builders/ivory-homes/builder-portal/) · [First Colony×Edge](https://firstcolonymortgage.com/edge/) · [Fieldstone preferred lenders](https://www.fieldstonehomes.com/preferred-lenders/) · [Lennar Utah promo](https://www.lennar.com/new-homes/utah/salt-lake-city/promo/uthlen_oydq326) · [DHI ABA disclosure](https://www.dhimortgage.com/affiliate/)
**DPA:** [Utah Housing Corp](https://utahhousingcorp.org/homebuyer) · [SB 240](https://utahhousingcorp.org/homebuyer/sb240/) · [Chenoa Fund](https://chenoafund.org/) · [Provo/Utah County DPA](https://www.provo.gov/705/Down-Payment-Assistance-Loan-Programs) · [Davis County](https://www.daviscountyutah.gov/ced/grants-and-community-development/homeownership-assistance) · [Own in Ogden](https://www.ogdencity.gov/259/Own-in-Ogden)
**Self-tour:** [NterNow](https://nternow.com/) · [UTour](https://www.utourhomes.com/how-it-works) · [Fine Homebuilding review](https://www.finehomebuilding.com/2026/04/20/smart-access-for-spec-homes) · [Visionary Homes (Utah)](https://visionaryhomes.com/blog/how-to-tour-a-model-home-on-your-own-time/)
**SEO/GEO:** [Google AI features guidance](https://developers.google.com/search/docs/appearance/ai-features) · [Princeton GEO study](https://arxiv.org/abs/2311.09735) · [Google LocalBusiness schema](https://developers.google.com/search/docs/appearance/structured-data/local-business) · [Google video SEO](https://developers.google.com/search/docs/appearance/video) · [Ahrefs on llms.txt](https://ahrefs.com/blog/what-is-llms-txt/) · [Unbounce conversion benchmarks](https://unbounce.com/average-conversion-rates-landing-pages/)
**Compliance:** [RESPA §1024.15 (CFPB)](https://www.consumerfinance.gov/rules-policy/regulations/1024/15/) · [DHI litigation coverage](https://www.nationalmortgagenews.com/news/dr-horton-dhi-mortgage-face-rico-accusations-in-lawsuit)
