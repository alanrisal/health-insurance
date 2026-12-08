# 02 — Coverage Pathways

Every place health coverage can come from, who qualifies, and how one pathway blocks or
unlocks another. Read this before shopping: the most expensive mistakes come from picking
a plan inside the wrong pathway.

---

## 1. Pathway interaction map

```
                       ┌──────────────── Medicare-eligible? ──────────────┐
                       │  yes: Medicare path; PTC ends the month          │
                       │  premium-free Part A is available                │
                       └──────────────────────────────────────────────────┘
Medicaid/CHIP-eligible (current monthly income + category)?
   yes -> Medicaid/CHIP; that person gets no PTC.
          Denied/terminated SOLELY for work requirements (2027+) -> still no PTC.
Employer coverage OFFERED (own / spouse's / parent's)?
   affordable (<=10.22% of household income, 2027) + minimum value -> no PTC (even if declined)
   unaffordable or not MV -> may decline and get PTC
   family members: judged on the FAMILY premium (family glitch fix)
ICHRA/CHOICE offered?
   accept -> no PTC (ever, that year, for covered members)
   decline: affordable -> no PTC; unaffordable -> PTC allowed
QSEHRA offered -> PTC reduced by the allowance (or zero if the QSEHRA is "affordable")
COBRA / retiree coverage -> blocks PTC ONLY if enrolled
TRICARE / VA health care enrolled -> no PTC
Otherwise -> marketplace with PTC if 100-400% FPL and lawfully present + eligible status
```

The rule of thumb: **offers block PTC; enrollment in public coverage blocks PTC; mere
eligibility for COBRA or retiree coverage does not.**

---

## 2. Employer-sponsored group coverage

- **Who**: employees and usually spouses and children under 26. Domestic partners at the
  employer's discretion.
- **Enrollment**: employer's annual OE (any month); HIPAA special enrollment for 30 days
  after marriage, birth, adoption or loss of other coverage (60 days for gaining or losing
  Medicaid/CHIP).
- **Affordability test (2027)**: employee's share for the *lowest-cost self-only plan that
  provides minimum value* ≤ **10.22%** of *household* income. Family members: the *family*
  premium share ≤ 10.22%. Minimum value = ≥60% AV and substantial inpatient and physician coverage.
- **Gotchas**:
  - Employers judge affordability with safe harbors (W-2, rate of pay, FPL); the exchange
    uses household income. A plan can be "affordable" for the employer's penalty purposes
    and still unaffordable for PTC purposes, or vice versa. The exchange test is what counts.
  - Wellness incentives: affordability is computed assuming the employee *fails* wellness
    programs (except tobacco programs, where it's assumed they pass).
  - Opt-out payments generally don't count unless conditional opt-outs meet the rules.
  - **Spousal surcharges/carve-outs**: some employers charge $50–$200/month to cover a
    spouse who has their own job offer, or exclude them. Compare to the spouse taking
    their own employer plan.
- Employer plan choice itself: see `12`.

## 3. ICHRA (now branded "CHOICE Arrangement") and QSEHRA

### ICHRA / CHOICE
- Employer gives a tax-free monthly allowance; the employee buys **individual-market**
  coverage (on- or off-exchange) or Medicare. Short-term plans, sharing ministries and
  indemnity plans **don't qualify**.
- CMS and SBA renamed ICHRA the "CHOICE Arrangement" administratively on Sept 3, 2026. The
  rules are unchanged; Congress has not codified it (the House version was stripped in the
  Senate).
- Employers can vary allowances by **class** (full-time, part-time, salaried, hourly,
  geography/rating area, seasonal, etc.) and within a class by age (up to 3:1) and
  family size. Classes can mix: some classes get a group plan, others ICHRA.
- **Affordability (2027)**: `(lowest-cost silver self-only premium for the employee − monthly
  self-only allowance) ≤ 10.22% × household income ÷ 12`. Use the LCS where the employee
  *lives* (employers may use a work-site safe harbor, Jan 1 age and prior-year LCS safe
  harbors). Run `scripts/aca_math.py ichra`; the Marketplace API also exposes
  `POST /households/ichra`.
- **Decision**:
  - Affordable → take it. PTC isn't available either way.
  - Unaffordable → the person may **opt out** (must actually opt out, in writing per the
    plan's process) and claim PTC. Compare: ICHRA allowance (tax-free) vs. PTC. With
    unaffordable ICHRAs the PTC usually wins for lower incomes; the allowance often wins
    for higher incomes and older people.
  - Accepting any amount of ICHRA = no PTC for the members covered by the ICHRA.
- **Family**: affordability is tested on the *employee's self-only* cost, even for family
  members (no family-glitch-style fix for ICHRA). If the self-only test passes, family
  members offered the ICHRA are also locked out of PTC.
- **Pre-tax premium balance**: if the allowance doesn't cover the premium, the employee can
  pay the rest **pre-tax through a cafeteria plan only for an off-exchange plan**. On-exchange
  balances must be paid post-tax. Same plan, same price, off-exchange → tax savings of
  ~20–35% on the balance. (Check whether the employer offers this "§125 for ICHRA".)
- **SEP**: a new ICHRA offer opens a 60-day SEP, and it can be used **60 days before** the
  ICHRA starts (so coverage begins on time). Non-calendar ICHRA plan years still sit on a
  calendar-year individual plan, so the **deductible resets on Jan 1**, not the ICHRA
  renewal date.
- **Substantiation**: employees must attest to coverage and submit proof of premium payment.
  Unused allowance usually stays with the employer.
- **Portability**: the individual plan belongs to the employee. If they leave the job, they
  keep the plan (and may then qualify for PTC via an SEP to change plans, or report the
  change to start APTC).
- **Medicare**: an ICHRA can reimburse Medicare Part B/D/Medigap/MA premiums if the employer
  designs it that way (there are MSP rules for employers with 20+ employees).
- **HSA**: since 2026 every bronze and catastrophic individual plan is HSA-eligible, so an
  ICHRA bronze + HSA is now a strong combination (IRS Notice 2026-5 confirmed bronze/catastrophic
  bought with ICHRA dollars count).

### QSEHRA (employers with <50 FTEs, no group plan)
- 2027 limits (Rev. Proc. 2026-35): **$6,700 self-only / $13,550 family** per year (2026: $6,450 / $13,100). Prorated for partial years.
- Reimburses individual premiums and medical expenses; requires MEC.
- **PTC is reduced dollar-for-dollar by the monthly QSEHRA allowance**; if the QSEHRA is
  "affordable" (LCS − allowance ≤ 10.22% of income), there's no PTC.
- Employees must report the QSEHRA amount to the exchange.
- If the employee doesn't have MEC, QSEHRA reimbursements are taxable.

## 4. ACA individual market (marketplace and off-exchange)

- **Guaranteed issue**, no pre-existing exclusions, essential health benefits, out-of-pocket
  maximum ($12,000 self / $24,000 family in 2027; bronze and catastrophic may go to
  $15,600 / $31,200 under the 2027 Payment Notice), preventive care at $0.
- **On-exchange** (HealthCare.gov or the state exchange): the only place APTC/CSR can be
  used. Also enhanced direct enrollment sites (HealthSherpa, carrier sites) that connect
  to HealthCare.gov. Note: **carrier EDE sites typically show only that carrier's plans.**
- **Off-exchange** (direct from carrier or broker): no APTC, can't claim PTC at tax time.
  Use cases: income over 400% FPL; **off-exchange-only silver plans priced without the CSR
  load** (in some states, cheaper than the same plan on-exchange); ICHRA pre-tax payroll;
  plan designs or HSA plans only sold off-exchange (e.g., Maine lists bronze/silver HSA
  plans available only off-exchange for 2027).
- **Eligibility**: reside in the service area, lawfully present (citizens, nationals and
  most lawfully present immigrants can *buy* on-exchange), not incarcerated, not enrolled
  in Medicare (selling QHPs to Medicare enrollees is restricted).
- **Catastrophic plans**: under 30, or 30+ with a hardship or affordability exemption
  (2027: the cheapest available coverage costs more than 8.50% of household income). The
  2025 expansion (people under 100% or over 250% FPL) is **paused by court order** for PY2027.
  No APTC on catastrophic plans. Multi-year catastrophic plans (up to 10 years) are allowed
  from 2027 if the issuer offers them and the state permits; HSA-eligible since 2026.

## 5. Medicaid and CHIP

- **Adults (expansion states)**: up to 138% FPL, using **current monthly** income. In
  non-expansion states adults generally qualify only in narrow categories (parents at very
  low incomes, disability, pregnancy).
- **Non-expansion states (10)**: AL, FL, GA (Pathways waiver to 100% FPL with work
  requirements), KS, MS, SC, TN, TX, WI (covers adults to 100% FPL by waiver, so no gap), WY.
  Adults under 100% FPL there are in the **coverage gap** (no Medicaid, no PTC). See `09`.
- **Pregnancy**: much higher limits (often ~185–220%+ FPL); 12-month postpartum coverage
  in nearly every state. Apply any time; often retroactive.
- **Children / CHIP**: typically 200–300%+ FPL depending on state. Kids can be on CHIP while
  parents are on a marketplace plan.
- **Enroll any time**. Retroactive coverage: up to 3 months before application, **cut to 1
  month for expansion adults and 2 months for others on applications from Jan 1, 2027** (OBBBA).
- **2027 changes (OBBBA)**: work/community-engagement requirements for expansion adults
  19–64 (80 hours/month; exemptions for parents of young children, medically frail, etc.),
  required in 43 states + DC by Jan 1, 2027 (some states may get good-faith extensions);
  **6-month redeterminations** for expansion adults; cost-sharing for expansion adults over
  100% FPL from Oct 2028. Losing or being denied Medicaid *solely* for not meeting work
  requirements also makes the person **ineligible for PTC**.
- **Medicaid vs. marketplace at the boundary**: because Medicaid uses current monthly
  income and PTC uses projected annual income, people can be eligible for both at once in
  different months. A marketplace application that "assesses" someone as Medicaid-eligible
  blocks APTC until Medicaid denies them.
- **Medically needy / spend-down**: some states let people with high medical bills qualify.

## 6. Basic Health Programs and state programs

- **New York Essential Plan**: as of July 1, 2026 covers up to 200% FPL again (BHP rules);
  ~450K people at 200–250% FPL moved to QHPs.
- **Minnesota MinnesotaCare** (BHP, up to 200% FPL).
- **Oregon Bridge** (BHP, 138–200% FPL).
- **State subsidies** (2027): New Mexico fully backfills the expired enhanced credits;
  California subsidizes 138–200% FPL (expanded to 165–200% for 2027) plus state CSR
  enhancements; New Jersey, Maryland, Colorado, Washington (Cascade Care Savings),
  Massachusetts (ConnectorCare up to 500% FPL; verify for 2027), Connecticut (Covered CT),
  Vermont; Rhode Island and Virginia added state subsidies for 2027. Always check.
- **Undocumented immigrants**: some states offer state-funded coverage for certain groups
  (e.g., CA Medi-Cal for some adults, though enrollment freezes and premiums were added;
  Washington's Cascade Care Savings for undocumented people; Colorado OmniSalud). Check
  the current status; budgets cut several of these in 2025–2026.

## 7. Medicare (for transitions)

- **Eligibility**: 65+, SSDI after 24 months, ESRD, ALS (immediately with SSDI).
- **Initial enrollment period**: 7 months around the 65th birthday month. Enroll in the 3
  months before to avoid a gap. Late Part B penalty: 10% per 12-month period, for life.
- **Working past 65 at an employer with 20+ employees**: can delay Part B without penalty
  (SEP for 8 months after employment or coverage ends). **COBRA and retiree coverage do NOT
  count** as current-employment coverage for that SEP. This is a classic, expensive trap.
- **Marketplace interaction**: once premium-free Part A is available, PTC ends. If someone
  pays for Part A (insufficient work quarters), they may choose the marketplace instead.
- **HSA**: contributions must stop the month Medicare starts. Part A enrollment is
  retroactive up to 6 months when applied for after 65, so stop HSA contributions 6 months
  before applying.
- **Medigap guaranteed issue**: 6 months after Part B starts (in most states); after that,
  medical underwriting in most states, so choosing Medicare Advantage first can trap a person
  out of Medigap later.
- 2027: Part D out-of-pocket cap $2,400; MA in-network MOOP up to $9,850; Part B premium
  ~$209/month (verify; see `13`). IRMAA uses income from 2 years prior.

## 8. COBRA and state continuation

- Keep the exact employer plan for 18 months (up to 29 for disability, 36 for dependents
  after divorce or death). Cost: up to **102%** of the full premium (150% during a disability extension).
- **60 days to elect** from the later of loss of coverage or the notice; **coverage is
  retroactive** to the loss date; **45 days after election** to pay the first premium.
- **The free option**: a person can wait to elect COBRA while uninsured and elect it only
  if something happens in the window (it's retroactive). Combine with the marketplace SEP
  (60 days from loss) carefully: if they use the marketplace, start the plan as of the first
  of the next month.
- **COBRA is usually worse than the marketplace** for anyone PTC-eligible. It wins when:
  the deductible/out-of-pocket has largely been met that year; a critical provider or drug
  is only covered there; it's for a short bridge; income is over 400% FPL and the group
  plan is cheaper than individual coverage for that age.
- **Trap**: voluntarily dropping COBRA mid-year is *not* a qualifying event. Exhausting
  COBRA (end of the 18 months) is. Employers end COBRA subsidies → that's a QLE.
- State "mini-COBRA" laws cover small employers (<20 employees) in many states.

## 9. Other public and quasi-public coverage

- **TRICARE** (military families, retirees, Reserve Select), **VA health care**
  (enrollment counts as MEC), **CHAMPVA**.
- **Indian Health Service** (IHS) access isn't MEC by itself, but tribal members have
  special marketplace rules: monthly SEP; zero cost-sharing plans ≤300% FPL; limited
  cost-sharing plans at any income (no cost-sharing at IHS/tribal/urban Indian providers).
- **Student health insurance plans** (SHIP): MEC; often good value for students far from
  home; compare with a parent's plan networks.
- **Peace Corps, AmeriCorps** programs, refugee medical assistance (time-limited), etc.

## 10. Non-ACA products (know them, label them, rarely recommend them)

| Product | What it is | Main risks | When it may be reasonable |
|---|---|---|---|
| **Short-term limited-duration (STLDI)** | Medically underwritten, temporary coverage | Pre-existing exclusions, post-claims underwriting/rescission, benefit caps, no MOOP, no maternity/mental health/Rx in many plans. Federal 2024 rule caps it at 3 months initial / 4 months total, but enforcement was paused in Aug 2025 and a new rule is pending; **many states ban or limit it** (CA, NY, NJ, MA, RI, CO, VT, DC and others) | Healthy person bridging a short gap with no SEP and no Medicaid, who understands it may not pay for anything they already have |
| **Health care sharing ministry (HCSM)** | Members "share" bills; not insurance | No legal obligation to pay; preexisting limits; caps; religious exclusions (contraception, abortion, births to unmarried members, injuries without helmets or seat belts); you pay providers and wait for reimbursement; lawsuits over misleading marketing; ~30–50% cheaper because they can reject sick people | Rarely. Only if the person accepts that the big claim may not be paid. **Not ICHRA-eligible, not MEC for state mandates** in most mandate states |
| **Farm Bureau plans** (AL, AR, FL, IN, IA, KS, MO, NE, ND, OH?, SD, TN, TX, WI, and maybe MS; verify) | State law declares them "not insurance"; medically underwritten | Can decline or exclude pre-existing conditions; not ACA-compliant; no PTC | Healthy unsubsidized (>400% FPL) people in those states; once accepted they generally can't be dropped or re-rated for getting sick (TN-administered states). Can be 30–50% cheaper than unsubsidized ACA plans |
| **Fixed indemnity** (hospital indemnity, accident, critical illness) | Pays a fixed cash amount per event | Not comprehensive; pre-existing lookbacks (e.g., 12 months); low loss ratios; heaped commissions (50%+ in year 1) drive aggressive sales | As a **supplement** to an ACA bronze plan, for someone who wants cash to cover the deductible. Check if they already have one through work, and **file the claims** (most holders never do) |
| **Discount medical plans** | Discounts at participating providers | Not insurance | Almost never |
| **Direct primary care (DPC)** | Monthly fee for unlimited primary care | Doesn't cover hospital, specialists, emergencies | Paired with a bronze/HSA plan; since 2026 DPC fees up to $150/month (self) or $300 (family) are HSA-compatible and HSA-payable |
| **Association health plans** | Small businesses banding together | 2018 expansion rule rescinded in 2024; older AHPs exist; check state regulation | Rare |
| **Small-group plan via own business** | Owner + employees on a group plan | Most states require at least one non-spouse W-2 employee; in TX, LA, SC a two-spouse company may qualify; access to PPOs not sold individually | Self-employed couples needing a broad PPO network |
| **PEO plans** | Small employer joins a professional employer organization's large group | Pricing via the PEO's underwriting; leaving the PEO means leaving the plan | Small businesses; not individuals |

**Always** show a person considering a non-ACA plan:
1. Their actual subsidized ACA price (many junk-plan buyers qualify for large subsidies).
2. The bronze ACA plan's out-of-pocket maximum vs. the non-ACA plan's caps and exclusions.
3. Whether it's legal or sold in their state, and whether it counts for their state's mandate.
4. Who is paid what to sell it (broker commissions on non-ACA plans are much higher).

## 11. Spouse, parent and household strategies

- **Split families** often win: e.g., employee on employer self-only (cheap), spouse and
  kids on the marketplace with PTC (if the family premium is unaffordable), or kids on CHIP.
- **Under 26 on a parent's plan**: allowed regardless of marriage, residence, school or
  financial dependency. But if the young adult isn't the parent's tax dependent, they may
  get PTC on their own *only if not offered affordable coverage of their own*. Being
  eligible for the parent's plan **doesn't block PTC** unless they're in the parent's tax
  household (and then the parent's offer is tested).
- **Domestic partners**: some employers cover them, taxed as imputed income. On the
  exchange, unmarried partners are separate tax households unless one claims the other.
- **Marriage changes everything**: one tax household, combined MAGI; can push a couple
  over 400% FPL (the "marriage penalty" in PTC). Model before and after.
- **Divorce/separation**: tax households split; each parent's PTC depends on who claims
  which child; COBRA for the ex-spouse up to 36 months.

## 12. Bridging gaps (when there's no enrollment window)

In order of preference:
1. Find an SEP you didn't know you had (`11`): moved with prior coverage, gained
   citizenship or lawful presence, newly ICHRA-offered, income change that newly qualifies
   for APTC (only for current enrollees), exceptional circumstances, exchange error,
   domestic abuse, a carrier's misconduct.
2. Medicaid/CHIP (any time) if eligible in the current month.
3. Spouse's or parent's employer special enrollment (30 days).
4. COBRA retroactive election (if within 60 days).
5. State-specific programs (pregnancy SEP states, state BHPs).
6. Short-term or HCSM as a labeled last resort, if legal, with risk disclosure.
7. Cash-pay strategy plus a plan for the next OE: DPC, cash-price imaging/labs, hospital
   charity care (nonprofit hospitals must have financial assistance policies), negotiated
   self-pay rates, good faith estimates (No Surprises Act protects the uninsured with GFEs).
