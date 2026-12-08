# 08 — Traps and Hidden Knowledge (what brokers miss or won't tell you)

Check every recommendation against this list. Each entry: **the trap → why it happens →
what the agent does.** Grouped by where they bite.

---

## A. Incentive traps (who's selling you what)

1. **Junk-plan steering.** Short-term plans, indemnity plans, health care sharing
   ministries and some discount plans aren't bound by ACA medical-loss-ratio rules, so they
   pay **15–25% commissions** (heaped first-year commissions of 50%+) vs ~5% or flat fees
   for ACA plans. Search ads for "Obamacare plans" often lead to lead-gen sites selling
   these. → Always price the ACA plan with subsidy first; many junk-plan buyers qualify for
   $0–$50 ACA plans.
2. **Broker conflicts on plan choice.** Commissions differ by carrier and plan and are
   rarely disclosed. Carriers have historically cut commissions for SEP enrollments
   (higher risk), so brokers may deprioritize SEP clients. "Medicare hotlines" are usually
   broker lines. → Recommend from the full crawl; disclose that neutral help exists
   (exchange call center, navigators where funded, state assistance programs, SHIP for Medicare).
3. **Walled gardens.** Carrier-run enhanced direct enrollment sites may show only that
   carrier's plans. → Always compare against the exchange or full API list.
4. **Unauthorized switching and phantom enrollment.** Rogue brokers enrolled people
   without consent (CMS cancelled ~760K suspected phantom enrollments in Sept 2026; new
   broker registrations on the federal platform paused to Feb 2027). → Check the person's
   actual application on HealthCare.gov: who's the agent of record, what plan, what income.
   Fix wrong income before it becomes a tax bill.
5. **"$0 plan" marketing.** $0-premium bronze can carry a $7,500–$15,600 MOOP. NBPP 2027
   bans false "always $0" claims, but the framing persists. → Always show the worst case.
6. **Vertical integration.** Insurers that own PBMs, specialty pharmacies and provider
   groups (payments to their own subsidiaries count as "medical claims") have an incentive
   to steer you to owned services. → Not a reason to avoid a plan, but expect mandatory
   specialty pharmacy or narrowed choices; check.

## B. Subsidy and tax traps

7. **The 400% FPL cliff is back (2026+).** $1 over = no PTC; for an older couple that can
   mean $15–25K/yr. → `aca_math.py cliff`; MAGI levers (pre-tax 401k/IRA, HSA, timing).
8. **No repayment cap from tax year 2026.** Underestimating income now means repaying the
   full excess APTC. → Honest projection; take less APTC if income is volatile.
9. **MAGI ≠ take-home or W-2 box 1.** Adds untaxed foreign income, tax-exempt interest and
   non-taxable Social Security; includes dependents' income only if they must file.
   → Use the `03` MAGI checklist.
10. **Wrong household.** Tax household, not who lives together. A child claimed by a parent
    in another house; unmarried partners; adult children; married filing separately
    (no PTC except abuse/abandonment exception). → Rebuild the tax household.
11. **The silver-only CSR rule.** CSR exists only on silver plans; picking gold at 160% FPL
    forfeits a $0–$800 deductible plan.
12. **Silver loading creates cheaper gold and $0 bronze.** Many people never look past
    silver. → Always compare gold/bronze net premiums.
13. **Default auto-renewal.** Auto-renewal keeps you in a plan (or a crosswalked plan)
    whose premium, network or formulary changed, and with an APTC based on old income.
    → Always actively shop; check `/crosswalk`.
14. **Failure to reconcile / 1095-A.** Not filing Form 8962 can cost APTC later (not
    disqualifying for 2027 coverage after the Maryland ruling, but it can come back).
15. **Immigration-status changes (2026–2027).** Many lawfully present people lost PTC
    eligibility; mixed-status families should still apply for eligible members.
    → `03` immigration table; never ask for undocumented members' status beyond need.
16. **Employer-offer bar.** An "affordable" offer (≤10.22% of household income, 2027)
    bars the employee from PTC even if the plan is bad. Family members are tested on the
    family premium (family glitch fix). → `aca_math.py employer`.
17. **Medicaid "gap" and income-based SEP.** Below 100% FPL in non-expansion states: no
    PTC. From 2026, enrolling through the low-income SEP gives no PTC. Medicaid denial
    solely for work requirements also blocks PTC.

## C. Plan design traps

18. **Same deductible, different plan.** Two plans with identical deductibles can differ on
    which services skip the deductible (copays for PCP, generics, urgent care). → Compare
    the cost-sharing map, not headlines.
19. **Separate drug deductible.** Some plans have a $500–$2,000 drug deductible on top of
    the medical one. Bronze often has specialty drugs at 50% after deductible.
20. **Aggregate family deductible.** One sick member can pay the whole family deductible
    before coinsurance. → Prefer embedded deductibles for families with one high user.
21. **What doesn't count to MOOP**: premiums, non-covered services, out-of-network care
    (except emergencies), balance bills, and on maximizer plans, the drug itself.
22. **Out-of-network = no coverage at all** on HMO/EPO (except emergencies); PPO OON
    MOOPs can be uncapped.
23. **Preventive vs diagnostic coding.** A free annual visit becomes billable when you ask
    about a problem; a screening colonoscopy that finds a polyp may become diagnostic
    (policy improved, but check); follow-up tests aren't preventive. → Tell people what
    triggers a bill.
24. **Observation status.** Overnight "observation" in a hospital is outpatient: different
    cost-sharing (and for Medicare, no SNF coverage after). → Ask "Am I admitted as
    inpatient or under observation?"
25. **Deductible reset timing.** Individual plans reset Jan 1. Hitting the deductible in
    November = schedule what you can before Dec 31. Big elective care in January = full
    deductible. Changing plans mid-year (SEP) resets accumulators in most cases.
26. **Cash prices don't count.** Paying a lower cash price often doesn't count toward the
    deductible unless the plan says so. Make the trade-off deliberately.
27. **Plan-year vs calendar-year mismatch** with employer plans, FSAs and HSAs.

## D. Network and access traps

28. **Ghost networks** (25–50% directory errors). → Phone verification protocol (`07`).
29. **Same brand, different network.** "Blue" on the exchange ≠ the employer Blue PPO.
30. **Facility vs physician.** In-network surgeon, out-of-network facility or anesthesia.
31. **Hospital-owned urgent care** charges facility fees; treated as hospital outpatient.
32. **Out-of-area kids and travel.** EPO/HMO for a college student out of state.
33. **Carrier exits and insolvency.** 11 carriers are exiting at least one state for 2027
    (Cigna leaving all 11 of its states). A mid-year insolvency resets deductibles.
    → Check carrier stability and history (`05`).

## E. Drug traps

34. **Copay accumulators/maximizers** (~40% of marketplace plans in 2026). (`07`)
35. **Mid-year formulary changes** and PA renewals. → Note PA renewal dates.
36. **Specialty pharmacy mandates** (often PBM-owned), mail-order requirements.
37. **GLP-1s for weight loss** usually excluded from individual-market plans; covered for
    diabetes with PA. Manufacturer cash programs may be the real path.

## F. Billing and claims traps

38. **Denials are common and rarely appealed.** In-network claim denial rates range 3–36%
    by insurer; <1% of denials are appealed, but appeals succeed often (insurers upheld
    66%). → Always appeal; request external review (`11`).
39. **Pregnancy generates 15–20 bills**, the baby gets its own facility bill and its own
    deductible (embedded plans), anesthesia often bills separately, and from 2027 the
    global OB package splits into 4 separately billed pieces. → Model it; add newborn
    within 30 days (60 in some plans/exchanges).
40. **Lab bills.** Genetic/specialty labs bill $10K+, then accept a few hundred cash.
    → Check network/eligibility first; ask for the cash price; dispute.
41. **Ground ambulance** isn't covered by the federal No Surprises Act (some states protect).
42. **Good faith estimates.** Uninsured/self-pay patients can dispute bills ≥$400 above
    the GFE within 120 days. Get a GFE for scheduled care.
43. **Coordination of benefits.** Two plans: birthday rule for kids (parent whose birthday
    comes first in the year is primary); medical bills delayed for COB questionnaires.
    Dual coverage is rarely worth it for adults unless one plan is free.

## G. Life-event and timing traps

44. **COBRA sticker shock → nobody checks the marketplace.** Job loss is an SEP; with
    lower income, marketplace + PTC is often far cheaper.
45. **COBRA "free option."** You have 60 days to elect and 45 more to pay, with coverage
    retroactive. If nothing happens, don't elect. (But don't voluntarily drop COBRA
    mid-year expecting an SEP: voluntary termination isn't a qualifying event; outside OE,
    you'd be stuck.)
46. **SEP windows are 60 days** (some events also allow before the event). Missing it =
    waiting to next OE. Marriage, birth/adoption, moving (with prior coverage), losing
    coverage, income changes into CSR/APTC eligibility (rules vary), citizenship. Pregnancy
    is an SEP only in some states (CO, CT, DC, IL, ME, MD, NJ, NY, RI, VT, VA).
47. **Turning 26** ends parent coverage (employer plans: end of month or year depending on
    plan; marketplace: end of the plan year). SEP applies.
48. **Turning 65.** Medicare enrollment windows are unforgiving; late-enrollment penalties
    for Part B and D are lifelong; PTC ends once eligible for premium-free Part A; HSA
    contributions must stop (Part A enrollment after 65 is retroactive up to 6 months, so
    stop contributions 6 months before applying).
49. **Late OE enrollment** (after Dec 15) starts Feb 1: a January gap.
50. **Effective date vs payment.** Coverage isn't active until the first premium
    (binder payment) is paid. Grace period with APTC: 3 months, but claims in months 2–3
    are pended and become your bills if terminated.
51. **Moving states mid-year** resets deductibles and requires a new state exchange.

## H. Product-specific traps (non-ACA)

52. **Health care sharing ministries**: not insurance, no guarantee, pre-existing condition
    limits, per-incident caps, religious exclusions (e.g., injuries while not wearing a
    helmet, births outside marriage), pay-then-reimburse. Works until the big claim.
53. **Short-term plans**: medical underwriting, pre-existing exclusions, post-claims
    underwriting (rescission). A short-term plan isn't minimum essential coverage, so its
    ending is **not** a qualifying event: no SEP into an ACA plan. State bans in CA, NY, NJ, MA, RI, CO, VT, and others.
54. **Fixed indemnity**: pays a fixed cash amount per event; useful only as a supplement;
    only ~1 in 10 holders ever file a claim. Check whether you **already** have one through
    work and file it after hospital stays.
55. **Farm Bureau plans**: underwritten; cheaper for healthy unsubsidized people in ~14
    states; can deny or rate for health; compare to ACA with PTC first.
56. **Medicare Advantage vs Medigap**: in most states, Medigap guaranteed issue is only
    around initial enrollment; leaving MA for Medigap later may require underwriting.

## I. Clever legal moves (show when they fit)

- Spousal options: compare each spouse's employer family plan, mixed coverage (one on
  employer, kids on CHIP/marketplace), spousal surcharges, spousal incentive HRAs.
- Two-spouse LLC small-group plan in TX, LA and SC (access to employer-market PPOs where
  the individual market has none); elsewhere a non-spouse employee is usually needed.
- MAGI management to cross into CSR or under the 400% cliff (`03`).
- Children's CHIP eligibility while parents buy marketplace coverage.
- HSA as a long-term account (pay cash, keep receipts, reimburse later).
- Choose a state-specific program: NY Essential Plan, MinnesotaCare, Covered California
  state subsidies, MA ConnectorCare, Cascade Care Savings, NM backfill, etc.
- Medicaid is based on current monthly income and open year-round; a month of low
  income can qualify someone between jobs.
