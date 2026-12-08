# 04 — Plan Anatomy

What is inside a health plan, mechanically, and which details move real money. Two plans
with the same deductible and premium can differ by thousands of dollars for the same person.

---

## 1. The cost-sharing stack (in the order money flows)

```
Provider bills "charges" (list price, mostly fiction)
   -> Plan "allowed amount" (contracted rate, in-network)  <- you never pay more than this in-network
      -> Is the service covered at all? (EHB, exclusions, prior auth, medical necessity)
         -> Is it preventive (USPSTF A/B, ACIP vaccines, HRSA women's/children's)? -> $0
         -> Copay before the deductible? (e.g., $40 PCP visit "not subject to deductible")
         -> Otherwise: deductible first, then coinsurance or copay
            -> Out-of-pocket maximum (MOOP) stops everything for covered in-network care
```

### Deductible
- Amount you pay for covered services before the plan pays (except for services exempted
  from the deductible).
- **Calendar-year** in the individual market (Jan 1 reset). Employer plans may run on a
  plan year. ICHRA plan year ≠ individual plan deductible year.
- **Separate drug deductible**: some plans have a medical deductible and a separate (or
  integrated) Rx deductible. Read the SBC.
- **Mid-year plan change usually resets the deductible to $0 progress.** Some carriers
  credit accumulators when you switch within the same carrier; most don't. Changing plans
  in October after meeting a deductible is usually a bad idea.

### Embedded vs. aggregate (non-embedded) family deductibles
- **Embedded**: each person has an individual deductible inside the family deductible.
  When one person hits their individual amount, their coinsurance starts even if the family
  total isn't met.
- **Aggregate**: the whole family deductible must be met before anyone gets coinsurance.
  Common in HDHPs (HSA rules require the family deductible to be at least the HDHP family
  minimum, so traditional HDHPs often use aggregate or a high embedded amount).
- **ACA rule**: the *out-of-pocket maximum* is always embedded at no more than the
  self-only MOOP ($12,000 in 2027) for any one person, even on family plans.
- For a family where one person is a heavy user: embedded deductibles matter a lot.

### Coinsurance vs. copay
- **Copay**: fixed dollars ($40). Predictable.
- **Coinsurance**: a percentage of the allowed amount (40%). Unpredictable, scales with price.
  "40% after deductible" on a $38,000 hospital stay hits the MOOP fast.
- Watch for **copays that apply after the deductible** ("$50 after deductible" is very
  different from "$50, deductible doesn't apply").

### Out-of-pocket maximum (MOOP)
- 2027 limits: **$12,000 self / $24,000 family** (bronze and catastrophic may go up to
  $15,600 / $31,200 under the 2027 Payment Notice, which is being litigated; check the SBC).
  HSA-qualified HDHPs that aren't bronze/catastrophic are capped at $8,700 / $17,400.
- Counts: deductible, coinsurance and copays for covered **in-network** EHB services.
- **Does not count**: premiums; out-of-network charges (on most plans) and balance bills;
  non-covered services; tobacco surcharge; amounts paid by manufacturer copay cards
  *if the plan uses an accumulator*; penalties for no prior authorization (some plans).
- Some plans have a separate out-of-network MOOP (PPOs); many HMO/EPOs have **no
  out-of-network coverage at all** (no MOOP protection out of network).

## 2. Metal levels and actuarial value (AV)

| Metal | AV target | De minimis range (current rules) | Typical use |
|---|---|---|---|
| Bronze | 60% | 58–62% (expanded bronze up to 65%) | Low premium, high deductible; HSA-eligible since 2026 |
| Silver | 70% | 68–72% (on-exchange silver 70–72%) | Benchmark for PTC; CSR variants |
| Gold | 80% | 78–82% | Lower deductible; often priced near/under silver in loaded states |
| Platinum | 90% | 88–92% | Rare in most states |
| Catastrophic | n/a | MOOP-level deductible; 3 primary care visits pre-deductible | Under 30 or exemption |

- **AV is a population average**, not a guarantee for one person. A plan with a low
  deductible but high specialty-drug coinsurance can be terrible for one person and
  great for another at the same AV.
- The 2027 AV calculator was updated with new utilization data, which forces more
  cost-sharing on 94% silver and platinum designs than in 2026.
- (A 2025 rule widened the de minimis ranges; that provision was vacated in June 2026.
  Expect slight design differences by state and plan year.)

## 3. Standardized vs. non-standardized plans

- On HealthCare.gov (and SBE-FP states), each carrier must offer **standardized options**
  ("Easy Pricing") at every network type and metal level where it sells
  non-standardized plans, and is limited to **two non-standardized plans** per network
  type, metal and service area. The 2027 Payment Notice tried to eliminate both; a July 16,
  2026 court stay kept them for PY2027.
- Standardized designs make many services **pre-deductible copays** (see `13` for the
  2027 table). They're easy to compare and often good for moderate users.
- Several state exchanges (CA, NY, MA, NJ, WA, CO, OR, DC, others) have their own
  standardized designs.

## 4. Network types

| Type | Out-of-network coverage | Referrals | Notes |
|---|---|---|---|
| HMO | None except emergencies | Usually PCP referral needed | Most common on exchanges; cheapest |
| EPO | None except emergencies | Usually none | "Broader HMO" without referrals |
| POS | Some OON with higher cost | Usually needed | Rare |
| PPO | Yes, higher cost; OON deductible/MOOP often separate or unlimited | No | Scarce in the individual market in many states (none in TX individual market) |
| Tiered network | Tier 1 providers cost less; Tier 2 more | Varies | Your doctor may be "in network" but in the expensive tier |
| Narrow / "value" network | Small subset of providers | Varies | Big premium savings; verify every must-have |

- **"Out-of-area"**: most individual HMO/EPO plans only cover emergencies outside the
  service area (often one state, sometimes a few counties). Kids at college and travelers
  need a plan with a national network or a separate local plan for the student.
- **Network ID**: plans from the same carrier often share a network. In the CMS Plan
  Attributes PUF, the `NetworkId` field tells you which plans share one (useful for
  deduplication when crawling).
- **Reference-based pricing (RBP)** and **non-network plans**: RBP pays a percentage of
  Medicare; no network means possible balance billing. Mostly self-funded employers today;
  the 2027 Payment Notice allows **non-network QHPs from PY2028**. Treat with caution.

## 5. Drug benefit anatomy

- **Formulary tiers**: typically generic / preferred brand / non-preferred brand /
  specialty (sometimes a preventive $0 tier and a separate specialty-preferred tier).
- **Utilization management**: prior authorization (PA), step therapy (try cheaper first),
  quantity limits. A drug "on formulary with PA + step therapy" may not be accessible quickly.
- **Specialty tier**: often coinsurance (30–50%) after deductible, or high copays. A $6,000/month
  biologic at 40% hits the MOOP in month 1 or 2. Then the plan pays the rest.
- **Medical vs. pharmacy benefit**: infused/injected drugs given in a clinic are billed
  under the medical benefit (subject to medical deductible/coinsurance; site-of-care rules).
- **Mandatory specialty pharmacy / mail order**: the carrier-owned pharmacy may be required.
- **Exception process** (ACA): request a non-formulary drug; standard decision within 72
  hours, expedited 24 hours; external review if denied.
- **Accumulators and maximizers**: see `07`. ~40% of marketplace plans used one in 2026.
- **Insulin**: the federal $35 cap is a Medicare rule; many states cap insulin in
  state-regulated commercial plans. Manufacturer programs also cap it.
- **GLP-1s for weight loss**: excluded by most marketplace and many employer plans; covered
  for diabetes. Some employer plans dropped obesity coverage in 2025–2026. Check the
  formulary *and* the PA criteria. Manufacturer direct-to-consumer cash programs exist
  (LillyDirect, NovoCare) at lower cash prices.

## 6. Essential health benefits and what's still not covered

EHB categories: ambulatory, emergency, hospitalization, maternity/newborn, mental health and
SUD, prescription drugs, rehab/habilitative, lab, preventive/wellness/chronic disease,
pediatric dental and vision. Each state's **benchmark plan** defines details.
Commonly not covered or limited: adult dental and vision, infertility treatment (state
mandates vary), bariatric surgery (state-dependent), weight-loss drugs, cosmetic, long-term
care, hearing aids (state-dependent), out-of-network care on HMO/EPOs, care abroad.
Abortion coverage varies by state law and plan; some states require it, others ban it in
exchange plans. Plans that cover it bill a separate small premium amount.

## 7. Preventive care: $0, until it isn't

- $0 for USPSTF A/B recommendations, ACIP vaccines, HRSA women's and children's guidelines
  (the Supreme Court upheld the USPSTF structure in 2025's *Kennedy v. Braidwood*).
- **Diagnostic vs. preventive coding trap**: a preventive visit becomes a billed office
  visit when a problem is discussed. A screening colonoscopy that removes a polyp is still
  preventive by rule; a colonoscopy after a positive stool test is also preventive under
  current guidance. Labs ordered "to check" a known issue are diagnostic.
- Contraception: at least one form per FDA method category at $0.

## 8. HSA eligibility (big change from 2026)

- **All bronze and catastrophic individual-market plans** (on-exchange, or off-exchange if
  the same plan is offered on-exchange) are HSA-eligible from Jan 1, 2026, regardless of
  their deductible design (OBBBA; IRS Notice 2026-5).
- Other plans must be HDHPs: 2027 minimum deductible $1,750 self / $3,500 family; MOOP
  ≤ $8,700 / $17,400; no non-preventive coverage before the deductible (exceptions:
  telehealth, permanently; certain chronic-condition preventive meds).
- **Direct primary care** at ≤$150/month (self) or $300 (family) no longer disqualifies HSA
  contributions and can be paid from the HSA.
- Disqualifiers: other non-HDHP coverage (a spouse's general-purpose health FSA!), Medicare
  enrollment, being claimed as someone's dependent, VA care received in the prior 3 months
  for non-service-connected conditions (with exceptions).
- 2027 limits: $4,500 / $9,000; +$1,000 at 55+.

## 9. Plan identifiers (useful when crawling and verifying)

- **HIOS plan ID**: 14 characters + variant. Example `12345TX0010001-04`:
  `12345` issuer ID · `TX` state · `001` product · `0001` plan · `-04` CSR variant.
- Same plan ID in two counties = same benefits; price varies by rating area.
- **Crosswalk**: at renewal, a discontinued plan maps to a successor plan (CMS Plan ID
  Crosswalk PUF; Marketplace API `/crosswalk`). The successor's network/formulary can differ.
- **Formulary ID** and **Network ID** live in the Plan Attributes PUF.

## 10. Reading the SBC (Summary of Benefits and Coverage)

Every plan must publish a standardized SBC. Read in this order:
1. Page 1: deductible(s) (overall and any separate Rx), MOOP, whether family amounts are
   embedded, network needed for referrals, services covered before the deductible.
2. "Common Medical Event" table: PCP, specialist, urgent care, ER, imaging, Rx tiers,
   outpatient surgery, hospital stay, mental health, pregnancy, home health, rehab.
   Note "deductible does not apply" markers.
3. Limitations and exceptions column (visit limits, PA requirements, step therapy).
4. Excluded services list.
5. **Coverage examples** (Peg is having a baby, Managing Joe's type 2 diabetes, Mia's
   simple fracture): standardized totals of what a person would pay. Great for quick
   comparison between plans, but they use national average prices.

## 11. Things that look the same and aren't

| Looks identical | Differs in |
|---|---|
| Same carrier, same metal | Network (narrow vs. broad), formulary, Rx deductible, service area |
| "$0 deductible" | Copays may be high; coinsurance on hospital may still apply |
| "In network" hospital | The ER doctors, anesthesiologist, radiologist or lab may be separate bills (NSA protects most of these at in-network facilities, not all) |
| "PPO" in two states | OON benefit size; balance billing exposure |
| HSA "eligible" | Whether the employer seeds it; custodian fees; investment options |
| Two silver plans with the same premium | Which services are pre-deductible; specialty Rx; mental health copays; out-of-area coverage |
