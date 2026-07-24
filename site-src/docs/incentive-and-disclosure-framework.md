# Incentive Framing & Disclosure Framework
## Summit Home Loans — Lender-Hosted Community Site (Utah)

**Prepared:** July 23, 2026 · *Planning guidance based on cited regulations — have compliance counsel confirm before launch. Not legal advice.*

The guiding principle, per your direction: **disclose what's required, qualify what could mislead, and skip everything else.** Below, every item is tagged **REQUIRED** (law/rule, cited), **RECOMMENDED** (protects against deception claims or is universal examiner expectation), or **SKIP** (not required — adding it is over-disclosure).

---

## 1. The $15,000 builder incentive — how to present it

**Framing that works (RECOMMENDED wording):**
> "Up to $15,000 from the builder — your choice: premium upgrades (appliances, finishes), closing costs, or a permanent or temporary rate buydown. Available when you finance through Summit Home Loans, the community's preferred lender."

**Qualifiers that must ride along (REQUIRED/RECOMMENDED):**
- **"You are free to obtain financing from any lender; the incentive will not apply to outside financing."** — Not a mandated federal form (no affiliation = no RESPA ABA disclosure), but this one sentence is what keeps an incentive-conditioned-on-lender arrangement clean under UDAAP/FTC Act deception standards. One sentence, once per page (footnote is fine). *(RECOMMENDED, strongly)*
- **"Subject to loan program limits on seller/builder contributions."** Interested-party contribution caps (FHA 6%, conventional 3% at <10% down, VA 4%, USDA 6%) mean not every buyer can apply all $15K to costs/buydowns. The calculator handles this dynamically. *(RECOMMENDED — prevents an impossible-promise claim)*
- Incentive is the **builder's**, on select homes, may change/end without notice. *(RECOMMENDED)*

**RESPA §8 note on the site itself (REQUIRED to structure correctly):** since Summit pays for a site that also markets the builder's homes, keep the site's dominant purpose Summit's own services (financing content, calculators, lender CTAs), attribute all property content to the builder/listing brokerage, and paper a simple co-marketing agreement with a fair-market-value allocation if the builder contributes content or money. Avoid anything that looks like Summit paying for referrals. (CFPB RESPA Section 8 FAQs; Zillow co-marketing precedent.)

---

## 2. Advertising rules that shape the site's copy (federal + Utah)

**Reg Z §1026.24 — trigger terms (REQUIRED):** if any page states a down payment amount/%, payment amount, number of payments/term, or finance charge, it must also state the down payment, terms of repayment over the full term, and the **APR (using that term)**, with a rate that's actually available. A stated simple rate may never be more conspicuous than the APR. Link-to-disclosure is permitted (commentary 24(e)-4) — the Ivory Homes "/terms" pattern.
- **"$15,000 toward upgrades or closing costs" alone is NOT a trigger term** — no APR needed. *(SKIP the APR block on pages that state only the incentive.)*
- "Payments from $1,899/mo" or "3% down" **IS** a trigger → full disclosure set.

**Buydown ads (REQUIRED):** advertising a 2/1 teaser rate requires showing each rate, the period it applies, the note rate for the remaining term, and the APR (composite, per commentary 24(c)-3). The calculator's "Full payment terms" table implements this pattern.

**FTC MAP Rule / Reg N (REQUIRED — prohibitions, not disclosures):** never misrepresent whether taxes/insurance are in a payment figure (our calculators include taxes, insurance, HOA, and MI and say so); never compare a *temporary* buydown payment to rent or to full-term payments without the full-term payment disclosed; never imply government affiliation when describing DPA programs. Keep copies of all materially different ads for **24 months** (Reg N §1014.5); Utah records rule effectively suggests 4 years *(RECOMMENDED: keep 4)*.

**"Zero down" claims (RECOMMENDED wording):** "$0-down options available for qualified buyers through VA, USDA, or down payment assistance programs — eligibility requirements apply" — never a bare "ZERO DOWN" (FTC v. Heritage Homes is the on-point enforcement case).

**"Own for less than you rent" (RECOMMENDED):** substantiate with the **full note-rate PITI+HOA payment** (not the teaser year), a sourced local rent benchmark, and stated assumptions. The rent-vs-own module should compare honestly by construction.

**Utah (REQUIRED):** no false/misleading advertising (Utah Code 61-2c-301(l)); advertise only under registered names/DBAs; the **Principal Lending Manager must review and approve marketing** (R162-2c-301a(2)(a)(viii)) — keep a dated approval record for each page/version. Display company + originating LO NMLS IDs and nmlsconsumeraccess.org on the site *(REQUIRED-in-practice under the SAFE Act model standard; universal examiner expectation)*.

---

## 3. The real-estate licensing boundary (the part you asked about)

Utah rule R162-2c-301a **prohibits** MLOs from real-estate-licensed activities — including advertising real estate for sale, doing CMAs, or advising on offer price — **but expressly permits co-advertising with a brokerage** when the ad clearly identifies (a) the brokerage/seller's contact info and role, and (b) the MLO's contact info and the specific mortgage services offered (R162-2c-301a(1)(e)(iii)–(iv)). That's the codified template — follow it and no elaborate disclaimers are needed.

**What this means in practice — one attribution block, not a disclaimer on every element:**

Place once in the footer (and on the /community and floor-plan pages):

> **"Property listings, pricing, availability, floor plans, site plan, and HOA information provided by [Listing Agent], [Brokerage] — [phone/email]. Summit Home Loans is the preferred mortgage lender for this community and provides financing services only; it is not the seller, builder, or a real estate brokerage and does not represent buyers or sellers in the purchase of real estate. For property questions, contact [Agent]."*

Route property-specific CTAs ("Ask about this home," tour scheduling questions, price/negotiation topics) to the agent; financing CTAs to Dillan. That behavioral separation matters as much as the text.

**Neighborhood/school/commute content:** general area information published by a lender is ordinary marketing, not licensed real-estate activity — no disclaimer needed beyond common-sense sourcing. *(SKIP special disclaimers here.)* Only content that advises on the *transaction* (what to offer, property value opinions, CMA-style comparisons) is off-limits entirely — don't publish it with a disclaimer; just don't publish it.

---

## 4. Calculator compliance (implemented in the prototype)

| Element | Treatment | Why |
|---|---|---|
| Rate input | **User-entered**, labeled "example rate you enter — not a rate offered by Summit; ask for a current quote with APR" | A consumer-driven tool isn't a rate advertisement; pre-populating "our rate" would be — and would require APR + availability |
| Payment output | Includes principal, interest, est. taxes, insurance, HOA, and MI, and says so | Reg N §1014.3(e) — misrepresenting tax/insurance inclusion is a named violation |
| 2/1 buydown display | Shows Yr-1 rate/payment, Yr-2, and Yrs 3–30 at the note rate, always together | Reg Z commentary 24(c)-3 buydown pattern; prevents teaser-only comparison (Reg N 1014.3(h)) |
| Cumulative comparison chart | Includes est. cash paid at closing so options compare on equal footing | Honest-comparison substantiation |
| IPC caps | Auto-warns when the $15K exceeds the program's contribution limit | Prevents advertising an impossible benefit |
| Disclaimer block | "Estimates for illustration only; not an offer of credit, rate quote, prequalification, or commitment to lend; not all applicants will qualify" + estimate caveats + NMLS/Utah licensing | Industry-standard stack (Rocket/Bankrate pattern) |
| DPA references | "Offered by government agencies and independent providers, not by Summit; funds limited; not affiliated with or endorsed by any government agency" | Reg N §1014.3(n) |
| Lead-form phone fields (when added) | TCPA consent language + STOP notice | Federal requirement for call/text marketing |
| TRID note | Calculator never collects the 6 application items (esp. SSN) and output is never labeled a "Loan Estimate" | Avoids triggering the 3-day LE obligation |

---

## 5. What to SKIP (over-disclosure you don't need)

| Item | Why you can skip it |
|---|---|
| **RESPA Affiliated Business Arrangement disclosure** | No ownership/financial affiliation exists — the ABA form doesn't apply, and adding it would falsely imply affiliation. The one-line "free to use any lender" sentence does the real work. |
| **Equal Housing *Lender* logo** | That mandate applies to FDIC banks/NCUA credit unions. As a nonbank broker, use the **Equal Housing Opportunity** logo instead (already in the footer). |
| **Multi-state licensing lists** | Utah-only: one line — "Licensed in Utah · NMLS #1790749 · nmlsconsumeraccess.org · not an offer to lend in any other state" — covers it. |
| **APR blocks on pages with no rates/payments/down-payment figures** | No trigger term, no Reg Z disclosure set. Keep incentive-only and lifestyle pages clean. |
| **Loan Estimate–style fee itemizations on the site** | LE is application-triggered only. |
| **Fair housing poster on the website** | Physical-office requirement only. |
| **Disclaimers on general neighborhood content** | Not licensed activity; ordinary marketing. |
| **llms.txt, excessive legal boilerplate per section** | One consolidated footer disclosure block + /terms page beats repeating disclaimers under every module. |

---

## 6. The /terms page (the one place fine print lives)

Single dedicated URL, footnote-linked from anywhere a number appears:
1. Current advertised offer (if any specific rate is ever advertised): rate, **APR**, as-of date, assumptions (FICO, LTV, loan type, points), availability ("actually available terms" — Reg Z 1026.24(a)).
2. Incentive terms: amount, eligible uses, select homes, preferred-lender condition, free-to-shop sentence, IPC-cap note, expiration.
3. Calculator assumptions (mirrors the on-page block).
4. DPA program caveats: funds limited, eligibility applies, administered by third parties, verified-as-of dates.
5. Licensing: Summit NMLS #1790749, LO NMLS IDs, Utah licensure, nmlsconsumeraccess.org link.
6. Property-information attribution block (§3 above).

**Operating cadence:** PLM reviews/approves each page version (dated record); ad archive kept 4 years; rates/program data carry visible "as of" dates and get a quarterly (or on-change) refresh.

---

### Key sources
[Reg Z §1026.24 (eCFR)](https://www.ecfr.gov/current/title-12/chapter-X/part-1026/subpart-C/section-1026.24) · [Official Interpretations to 1026.24](https://www.consumerfinance.gov/rules-policy/regulations/1026/interp-24/) · [Reg N / MAP Rule (12 CFR 1014)](https://www.ecfr.gov/current/title-12/chapter-X/part-1014) · [FTC — Heritage Homes case blog](https://www.ftc.gov/business-guidance/blog/2014/06/deceptive-mortgage-ads-hit-close-home) · [CFPB RESPA Section 8 FAQs](https://www.consumerfinance.gov/compliance/compliance-resources/mortgage-resources/real-estate-settlement-procedures-act/real-estate-settlement-procedures-act-faqs/) · [Utah Code 61-2c (PDF)](https://le.utah.gov/xcode/Title61/Chapter2c/C61-2c_1800010118000101.pdf) · [Utah Admin Code R162-2c-301a](https://www.law.cornell.edu/regulations/utah/Utah-Admin-Code-R162-2c-301a) · [Utah Code 61-2f (PDF)](https://le.utah.gov/xcode/Title61/Chapter2F/C61-2f_1800010118000101.pdf) · [NMLS unique ID display standard](https://mortgage.nationwidelicensingsystem.org/knowledge/products/nmls/pubs/aboutNMLS/reference/aboutNMLS/maps/topics/nmls_uniqueID_requiredUse.html) · [FDIC 12 CFR 338 (EHL logo scope)](https://www.ecfr.gov/current/title-12/chapter-III/subchapter-B/part-338/subpart-A) · [NC REC buydown advertising bulletin](https://bulletins.ncrec.gov/interest-rate-buydowns-are-you-violating-regulation-z/)
