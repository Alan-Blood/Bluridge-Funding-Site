# SEO / GEO Content Plan + Design Review
## First-Time Buyer Townhome Site — Northern Utah (Weber/Davis)

**Prepared:** July 23, 2026 · Companion to landing page prototype v2

---

# Part 1 — Long-Tail Keyword Strategy

## 1.1 What the research found

Buyer AI usage is the strongest trend signal: **45% of prospective buyers now use AI in their home search** (up from 37% a year ago), with payment estimation (43%) and mortgage math (33%) the top tasks — and the surveyed population skews military, exactly the Hill AFB-adjacent audience (Veterans United survey, June 2026). Meanwhile, the winnable Google real estate is program- and education-content, not listings: portal sites (Zillow/Redfin) own every "townhomes for sale [city]" query, but **Utah program queries, closing-cost queries, townhome-education queries, and Ogden/Hill AFB lifestyle queries are currently held by small local agent blogs, moving companies, and out-of-state builder sites** — beatable with better, dated, local content.

## 1.2 Priority keyword clusters (winnable → integrated into the site)

| Cluster | Example long-tail queries | Competition | Where it lives on the site |
|---|---|---|---|
| **Utah programs** (highest priority) | "utah $20,000 first time home buyer grant", "utah first time home buyer program 2026", "own in ogden program", "utah housing firsthome requirements", "down payment assistance davis county" | Weak — local blogs | /assistance page, DPA calculator, FAQ, guide #1 & #6 |
| **Affordability** | "how much house can I afford utah", "salary needed to buy a house in utah", "income needed for a 400k house", "is it cheaper to buy or rent in ogden" | Mixed — winnable with "utah" modifier | Payment wizard, rent-vs-own calculator, guide #2 |
| **Townhome education** | "what do townhome HOA fees cover", "townhouse vs house first time buyer", "are townhomes a good investment", "questions to ask when buying a townhome" | Weak — out-of-state builder sites only; zero Utah competition | HOA section, FAQ, guides #3 & townhome-vs-house |
| **Process/fear** | "what credit score do I need to buy a house utah", "buying a house with student loan debt", "how much are closing costs in utah", "how long does it take to buy a house" | Winnable with Utah angle (local agents already rank) | Wizard credit step, FAQ, guides #4 |
| **Local/lifestyle** | "is ogden utah a good place to buy a house", "best places to live near hill afb", "va loan hill air force base" | Very weak — travel sites & moving companies | Neighborhood section, guide #5, VA content |
| **AI-conversational** | "Should I keep renting in Ogden or buy a townhome?", "Explain the Utah $20,000 grant like I'm 25", "What's the total monthly cost of a $380k townhome including HOA?" | Open field | FAQ phrasings, answer-first guide intros, calculators' honest numbers |

**Skip as targets** (portal-locked): "new construction townhomes ogden utah", "townhomes for sale [city] under 400k", generic "how much house can I afford". Use them as page names only.

## 1.3 Article roadmap (13 pieces, priority order)

1. **The Utah $20,000 First-Time Buyer Grant in 2026: Why New Townhomes Qualify (and Resale Homes Don't)** — the structural advantage piece; almost nobody frames SB240's new-construction-only rule as a townhome story.
2. **Every First-Time Buyer Program in Weber & Davis County (2026): Own in Ogden, UHC FirstHome, and How to Stack Them** — county-level tables no national site maintains.
3. **What a $389,000 New Townhome Actually Costs Per Month in Weber County (PITI + HOA + Everything)** — total-cost transparency; the number renters actually want; feeds AI payment queries.
4. **How Much House Can You Afford in Northern Utah? Real Numbers for $60k–$110k Incomes** — worked examples at renter-realistic incomes.
5. **Rent vs. Buy in Ogden-Clearfield, 2026: Break-Even Math for Renters Paying $1,600+** — uncontested locally; links the rent-vs-own calculator.
6. **What Do Townhome HOA Fees Cover in Utah? A Line-by-Line Breakdown** — publish the community's actual budget categories; no local competitor does this.
7. **Townhome vs. House for Your First Home: An Honest Utah Comparison (Including the Downsides)** — candor wins AI citations; answers the Reddit/Blind "townhome regret" objections head-on.
8. **What Credit Score Do You Need to Buy Your First Home in Utah? (FHA, UHC, and Conventional in 2026)** — maps scores to actual Utah programs.
9. **Buying a House With Student Loans: How Utah Lenders Actually Calculate Your DTI** — student debt is a named top Utah FTB obstacle (KUER).
10. **Best Places to Live Near Hill AFB in 2026: BAH vs. Mortgage Math for Layton, Clearfield, Roy & West Haven** — military audience = heaviest AI users.
11. **How Long Does It Take to Buy a New-Construction Townhome? Utah Timeline From Pre-Approval to Keys** — new-build timeline is unique content.
12. **16 Questions to Ask Before Buying a New-Construction Townhome (From a Lender Who's Seen It Go Wrong)** — lender-side red flags: warranty, HOA reserves, insurance type.
13. **Moving to Ogden in 2026: Pros, Cons, and What $400k Buys** — outranks moving-company fluff with actual price/tax/commute data.

**Every article gets:** answer-first opening (complete answer in first ~150 words), question-form H2s using the verbatim PAA phrasings, a "Utah 2026 numbers" data table (the format AI engines quote), FAQ schema block, Dillan byline with NMLS + Person schema, primary-source links (UHC, Ogden City, HUD), and a visible verified-as-of date refreshed quarterly.

## 1.4 What was built into the landing page v2

- FAQ rewritten around researched PAA phrasings: credit score (Utah-program-mapped), student loans, "is a townhome a good first home," plus the existing program/incentive questions.
- New **guides section** — six tiles matching articles #1–#6/#10, establishing the content-hub structure (each becomes a real URL at build).
- Hero and meta copy target "new townhomes," "Weber County," "first-time buyer," "from the $300s," and the $20K program — the winnable entity set.
- The wizard itself is GEO bait: it produces the exact "total monthly cost including HOA" answer AI engines are asked for, with honest itemization.

---

# Part 2 — Changes Made in Prototype v2 (your punch list)

| Request | What was done |
|---|---|
| "Priced from the $300s" | Hero updated (was "low $300s") |
| Floor plan pricing | Aspen $389,000 · Birch $409,000 · Cedar $419,000 |
| Payment basis | All example payments: 3% down, conventional 30-yr fixed, 780 credit score, qualifying income |
| Trigger-term disclosures | Every displayed payment now carries the full Reg Z §1026.24(d)(2) set: down payment amount & %, loan amount, 360-payment repayment terms (including how payments change when PMI terminates), example rate **with estimated APR** (computed by an IRR solver that includes MI and est. prepaid finance charges), credit/income assumptions. Disclosure box sits directly beneath the plan grid and inside every wizard result — close proximity, not buried |
| Guided payment flow | Replaced the open calculator with a 4-step wizard: first-time buyer? → military service? → credit range + monthly income + available cash → pick a plan → result. Logic: military → VA (funding fee 2.15%/1.5%/1.25% financed, no MI); 700+ credit → conventional (FICO/LTV-tiered PMI estimates, auto-termination at 78% LTV modeled); 580–699 → FHA (1.75% UFMIP financed + 0.50/0.55% MIP, life-of-loan noted); below 580 → **no payment quoted** — routed to a "credit game plan" call instead. Income produces a payment-to-income check worded as "range programs allow," never "you qualify." Cash below the minimum down triggers the DPA pathway note (SB240 for first-timers, Chenoa for repeat buyers) |
| HOA copy | "HOA that earns its dues" → factual: "**What your $150/mo HOA covers** — exterior maintenance, roof reserves, snow removal…" |
| "Utah will help you buy this home" | Tempered to "**You may qualify for help to buy this home**" with eligibility qualifiers in the banner copy |
| Team section | Now "**Your neighborhood home team**"; performative framing removed; your role-clarifying line used nearly verbatim; agent card lists license # placeholder |
| Dillan's photo + NMLS | Real headshot pulled from summithomeloans.com (with initials fallback if the image is unavailable); NMLS #1337516 under his name and in the hero trust strip |
| Equal Housing Opportunity logo | Proper EHO house-with-bars logo added as inline SVG in the footer with the standard two-line wordmark |

---

# Part 3 — Design Review & Recommendations
*Audience: 28–40 first-time buyers — couples and single women — scanning on a phone, often parked outside the sign.*

## 3.1 Done in v2
- **Payment-anxiety-first UX.** The wizard leads with "about you," not numbers — research shows this audience's blocker is *believing they can qualify*, not comparing rates. Sub-580 users get empathy and a path, not a rejection.
- **Thumb-zone ergonomics:** 52px+ option buttons, full-width CTAs, sticky Payment/Tour/Call bar, one question cluster per screen-height.
- **Honesty as the visual brand:** every payment itemized, "estimate, not an approval" language inline, downsides acknowledged in FAQ — trust *is* the conversion strategy for first-timers burned by teaser marketing.
- Warmer emotional register: "Your First Home Could Be a Brand-New Townhome" over product-first headlines; the sign's script tagline reserved as the signature accent.

## 3.2 Recommended next (in priority order)
1. **Real photography is the single biggest upgrade.** Golden-hour exteriors, staged interiors shot on phones' aspect ratio (4:5/9:16), and at least one lifestyle shot with people who look like the demographic. Placeholder gradients currently do the structural job only. Real photos also feed local SEO and GEO image results.
2. **A 30-second vertical hero video** (muted autoplay, phone-framed): pull into the driveway → door code → walk in. It sells the self-tour and the homes in one asset and doubles as the Reels/Shorts retargeting creative.
3. **Female-forward review curation.** Single women are ~25% of first-time buyers (NAR 2025) — when pulling real Google reviews, lead with at least one single-buyer and one first-generation-buyer story.
4. **Progressive lead capture on the wizard result:** after showing the payment (never before — trust first), offer "text me this breakdown" as in the buydown calculator, with the scenario attached to the lead.
5. **Spanish toggle.** Weber County's Hispanic population is significant and Own in Ogden already publishes Spanish applications; even a translated wizard + assistance page is a differentiator no local competitor has.
6. **Performance budget for the QR moment:** hero under 100KB (AVIF), system font stack (already), zero third-party scripts above the fold, facade-loaded videos. Target LCP < 2.0s on 4G — the sign-scanner is standing on a sidewalk.
7. **Micro-interactions:** count-up animation on the payment reveal, subtle progress-bar fill on the wizard — small dopamine cues that fit the demographic without clutter.
8. **Exit ramp for the "not yet" visitor:** a low-commitment CTA ("Get the first-timer's guide by text") for the 80% who aren't ready to call — feeds the nurture sequence instead of losing them.

---

*Sources for Part 1: Veterans United AI survey (June 2026), UHC program pages, Ogden City, KUER/KSL/Homie market coverage, NAR 2025 buyer profile, and observed SERP competition across ~40 queries — full source list in the research appendix of the project brief.*
