# 06 — Cost Modeling: Total Annual Cost, Risk and Breakeven

Premium is only the price of admission. The real comparison is **what this household
will pay across the whole year under realistic scenarios, and how bad the worst year can
get.** Every recommendation must show three numbers per finalist:

1. **Fixed cost**: net premium × 12 (after APTC, ICHRA/QSEHRA, employer contribution,
   state subsidy), minus tax value of HSA contributions the plan unlocks.
2. **Expected cost**: fixed + out-of-pocket in the person's *likely* year.
3. **Worst case**: fixed + the out-of-pocket maximum that can actually apply to this
   household (embedded vs aggregate; in-network only; plus known non-covered costs).

Run them with `scripts/aca_math.py compare` (deterministic). Never eyeball.

---

## 1. Building the scenarios

Use the person's own utilization, not national averages. Build 3–5 scenarios:

| Scenario | What goes in it |
|---|---|
| **Baseline / quiet** | Preventive (free), 1–2 sick visits, current generics |
| **Known year** | Everything already planned or recurring: chronic visits, therapy weekly, every monthly drug × 12, scheduled surgery, pregnancy, ongoing specialist, labs, imaging |
| **Bad year** | Known year + one ER visit + imaging + a specialist series |
| **Catastrophic** | Inpatient stay / surgery / cancer / NICU → everything hits MOOP |
| **Life-event specific** | Pregnancy (see `09` maternity, now billed in 4 separate OB pieces from 2027), new diagnosis, starting a specialty drug |

Rules for allowed amounts (the price the plan would pay, which drives deductible/coinsurance):
- Prefer real prices: the insurer's price estimator, TiC rates, hospital price files,
  past EOBs ("allowed amount" column). Next best: regional typical ranges.
- Typical commercial allowed-amount ranges (order of magnitude, verify locally):
  PCP visit $120–200; specialist $200–350; urgent care $150–250; ER visit $1,500–3,500
  (lower-acuity ER visit ~$1,600); MRI $500–2,500 (freestanding vs hospital up to 5×);
  CT $400–1,500; colonoscopy (diagnostic) $1,500–4,000; uncomplicated vaginal delivery
  $12–20K total, C-section $18–30K+; inpatient day $3–6K; knee arthroscopy $5–12K;
  therapy session $100–200; specialty drug $2–10K+/month.
- Drugs: get the plan's tier for the exact RxCUI; model the tier's cost share × 12 fills
  (or 4 × 90-day mail fills). Specialty coinsurance on a $6K/month drug hits MOOP by
  month 1–3.
- Count **each person separately** when the plan has an embedded deductible; model the
  sick member and the family aggregate.
- Add costs the plan won't cover: out-of-network providers you'll keep seeing anyway,
  non-formulary drugs, excluded services (adult dental/vision, some fertility, bariatric
  in many states), balance billing risk.

## 2. The engine (what `simulate_oop` does)

For each service: if a flat copay applies and it isn't subject to the deductible, pay the
copay. Otherwise, the person pays 100% of allowed until the deductible is met, then
coinsurance (or copay after deductible). Everything stops at the MOOP. Preventive = $0
in network. Premiums and non-covered costs never count toward MOOP.

Known model simplifications (call them out if they matter):
- Separate Rx deductibles, per-day inpatient copays, visit limits, and tiered networks need
  extra rules. Model them by hand or extend the plan JSON.
- Family: run per person with embedded individual deductibles and caps, then cap total at
  the family MOOP. The script models one cost-sharing unit; for families, run each member
  and apply the family cap (or model the sick member alone if the others are quiet).
- Timing: deductible resets every January for individual plans (calendar year). A plan
  year that starts Feb 1 (late OE enrollment) still resets Jan 1 for most individual
  plans; employer plans may run on a non-calendar plan year.

## 3. HSA math

HSA value = contribution × marginal tax rate saved.
- Through an employer cafeteria plan: federal + state + 7.65% FICA (e.g., 22% + 5% +
  7.65% ≈ 35%).
- Self-contributed (marketplace, ICHRA without payroll): above-the-line deduction →
  federal + state only (no FICA saving), **but it also lowers MAGI** → may raise PTC or
  unlock CSR (see `03` levers). Model that second effect explicitly with `aca_math.py ptc`
  at the lower MAGI.
- 2027 limits: $4,500 self-only / $9,000 family, +$1,000 at 55+. Only if the person can
  actually fund it; don't credit tax savings to someone who can't spare the cash.
- From 2026 every on-exchange bronze and catastrophic plan is HSA-eligible (Notice 2026-5),
  plus off-exchange versions of plans also sold on exchange. Off-exchange-only bronze plans
  qualify only if they meet the normal HDHP rules (2027 HDHP: deductible ≥ $1,750/$3,500,
  OOP ≤ $8,700/$17,400). Confirm with the carrier.
- Non-HSA disqualifiers: any other non-HDHP coverage, including a spouse's general-purpose
  health FSA, Medicare enrollment (incl. automatic Part A at 65+ when claiming Social
  Security), TRICARE.
- HSA dollars roll over forever and can reimburse past qualified expenses later
  (keep receipts) — a "pay cash now, reimburse years later" strategy for savers.

## 4. Breakeven analysis

For two plans A (cheaper premium, higher cost sharing) and B:
```
premium gap      = (B_net_premium - A_net_premium) x 12
cost-sharing gap = A_oop(scenario) - B_oop(scenario)
B wins when cost-sharing gap > premium gap
```
State it in plain terms: "Gold costs you $1,200 more a year in premiums. It pays off once
your medical bills pass roughly $X, which happens if you have [an ER visit + MRI] or
[more than N specialist visits]." Run scenarios to find X (step allowed spend upward).
Also compare **worst cases**: the gap between MOOPs is the most the cheaper plan can cost
you beyond the premium savings.

## 5. Heuristics that are usually right (verify each time)

| Situation | Usual answer | Why / exception |
|---|---|---|
| 100–200% FPL, PTC-eligible | **Silver with CSR (94 or 87)** almost always dominates | AV 94/87 for silver price; $0–$800 deductible; MOOP $3,500–$4,000. Exception: very cheap gold in premium-alignment states, or $0 bronze for someone truly unable to pay any premium (risky: $12K+ MOOP) |
| 200–250% FPL | Silver 73 is weak (barely better than standard silver); compare to gold and $0 bronze | 2027 Silver 73: ded $2,900, MOOP $9,000 |
| >250% FPL with PTC | Look at **gold and bronze**, skip silver unless needed for a specific network | Silver loading: lowest gold can be cheaper than benchmark silver ($694 vs $703 avg for a 40-yo in 2027; ~20 states where lowest gold < benchmark) |
| Healthy, can fund HSA | $0 or cheap bronze + HSA | HSA deduction also lowers MAGI. Exception: anyone with known high use where MOOP is likely |
| Known high use (MOOP is likely) | Minimize **premium + MOOP** | If you'll hit MOOP anyway, the plan with lowest (premium × 12 + MOOP) wins; deductible doesn't matter |
| >400% FPL (no PTC) | Check **off-exchange silver** (no CSR load) and bronze; ICHRA/spouse options; MAGI reduction to get back under 400% | Cliff: one dollar over = full price |
| Tobacco user | Compare all options. APTC is calculated on the non-tobacco benchmark, so the surcharge is fully out of pocket | Surcharge up to 50% (state-limited/banned in CA, MA, NJ, NY, RI, VT, DC; some states cap lower). Ask about cessation programs that waive surcharge (employer) |
| Family with one sick member | Plans with **embedded** deductibles and individual MOOPs | Aggregate family deductible can make one member pay the whole family deductible |
| Pregnancy expected | Lowest MOOP plan with the right hospital; check all 4 OB billing pieces + baby's separate cost-sharing | Baby is a separate member: own deductible on embedded plans |
| Unsubsidized, under 30 | Compare catastrophic vs bronze | Catastrophic gets no APTC; with PTC, bronze is usually cheaper net |
| ICHRA allowance > cheapest plan | Look for plans that use the whole allowance well; excess is usually lost | Allowances can't be paid out as cash (taxable), so pick the best plan the allowance covers |

## 6. Cash-flow and risk tolerance

Ask (or infer) two things: **how much cash could you pay in one month without debt?** and
**how much do you hate surprise bills vs. monthly premiums?**
- If worst case > liquid savings, prefer lower MOOP even at higher premium, or plan a
  hospital financial-assistance / payment-plan strategy (nonprofit hospitals must have
  charity-care policies; see `11`).
- Deductibles hit in the first months; a January surgery costs the full deductible in
  January.
- Monthly premium after APTC must fit the budget **every month** for a year; missed payments
  trigger the grace period and termination (`11`).

## 7. Reconciliation risk (part of total cost)

APTC is an advance on a tax credit. If income comes in higher than projected, the person
repays the excess at tax time, with **no repayment cap from tax year 2026**. Over 400%
FPL the person repays *all* APTC.
- Variable-income people: estimate honestly; consider taking less than the full APTC
  (the exchange lets you choose) and claiming the rest at tax time.
- Model the repayment as a cost in a "income comes in higher" scenario using
  `aca_math.py ptc` at the higher MAGI.
- See `03` for MAGI levers (pre-tax retirement contributions, HSA, timing of income).

## 8. ICHRA / QSEHRA math

- **ICHRA**: net premium = plan premium − monthly allowance (floored at 0, excess usually
  forfeited). If the ICHRA is *unaffordable* (LCS self-only − allowance > 10.22% of
  household income / 12) the employee may **opt out** and take PTC instead; compare both:
  `aca_math.py ichra` + `aca_math.py ptc`. If affordable, PTC is barred for everyone covered
  by the offer, even if the PTC would have been bigger.
- Off-exchange purchase + employer's cafeteria plan = balance paid pre-tax (FICA + income
  tax). Compare that tax saving with any reason to buy on-exchange.
- **QSEHRA**: the PTC is reduced by the QSEHRA allowance; if the QSEHRA is affordable
  (benchmark silver self-only − allowance ≤ 10.22% of income), no PTC. Up to $6,700 /
  $13,550 for 2027.
- Allowance tiers by age/family size: get the exact number for the household's tier.

## 9. Worked example (computed with the script)

Single coverage unit, 2027 standardized plans; APTC $600/month; self-funded HSA
contributions of $4,500 at a 25% marginal rate for the bronze plan.
Plans in `scripts/examples/plans_2027_standardized.json`, scenarios in
`scripts/examples/scenarios_example.json`.

```
python3 scripts/aca_math.py compare --plans scripts/examples/plans_2027_standardized.json \
  --scenarios scripts/examples/scenarios_example.json --aptc-monthly 600 \
  --hsa-tax-rate 0.25 --hsa-contrib 4500
```

| Plan | Net premium/yr | Quiet | Chronic | ER+imaging | Surgery = worst |
|---|---|---|---|---|---|
| Expanded Bronze + HSA | $0 | −$1,015 | $6,635 | $2,875 | $10,875 |
| Standard Silver | $1,236 | $1,336 | $2,776 | $5,176 | $11,536 |
| Silver 87 (CSR) | $1,236 | $1,296 | $2,276 | $3,026 | **$4,836** |
| Gold | $1,128 | $1,218 | $2,448 | $4,108 | $9,728 |

Reading it back: if this person qualifies for Silver 87 (150–200% FPL), it wins every
scenario except the quiet year, and its worst year is $5–6K better than anything else.
Without CSR, gold beats standard silver everywhere (silver loading), and bronze + HSA wins
only if the year stays quiet *and* the person can fund the HSA. Negative = net gain
from HSA tax savings beyond spending.

## 10. Presenting the numbers

- Lead with the decision-relevant range ("$1,300–$4,800 for the year on Silver 87;
  $0–$10,900 on bronze").
- Show the worst case as a number with the conditions ("if you're hospitalized").
- Round to the nearest $50–100 in prose; exact values in the table.
- Label every input as verified / estimated / assumed (see `10`).
