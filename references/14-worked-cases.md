# 14 — Worked Cases (2027 rules)

Calibration examples showing the gates, the math (all from `scripts/aca_math.py`), and
how the answer is explained. Benchmark premiums are illustrative; always use the real
county numbers. Personas are fictional.

---

## Case 1 — Single gig worker, 175% FPL, takes one generic and sees a therapist
- **State**: 34, single, HealthCare.gov state, MAGI $28,000 (net 1099 after expenses),
  benchmark $703.
- **Math**: `ptc --magi 28000 --size 1 --benchmark-monthly 703` → 175.4% FPL,
  applicable 5.56%, APTC **$573/mo**, CSR **87**.
- **Gate result**: Silver 87 (ded $800, MOOP $3,600) costs about $130/mo net. Bronze is
  ~$0 but has a $7,500 deductible; weekly therapy (~50 visits) would cost far more on bronze.
- **Verify**: therapist in network on the specific silver plan (mental health directories
  are the worst); generic tier.
- **Explain**: "Silver 87 costs about $130 a month and caps your worst year at $3,600 plus
  premiums. Bronze is free monthly, but your therapy alone would cost about $5,000+ before
  the plan pays much." Trap check: gig income volatile → estimate honestly; no repayment
  cap.

## Case 2 — Couple, 240% FPL, one spouse on a brand-name drug
- **State**: ages 45/47, MAGI $52,000, benchmark (couple) $1,310.
- **Math**: 240.3% FPL, applicable 8.30%, APTC **$951/mo**, CSR **73** (weak).
- **Gate result**: Compare Silver 73 (ded $2,900, MOOP $9,000) with gold (ded $2,500, MOOP
  $8,600) — if lowest gold ≈ benchmark silver (silver loading), gold is better for the
  same money. Check the brand drug's tier on each.
- **MAGI lever**: $1,500 into a traditional IRA would drop them to ~233% FPL; still 73.
  Getting under 200% (MAGI ≤ $43,280) would unlock Silver 87 — usually not feasible.
- **Explain**: "Your silver discount at this income is small; gold costs about the same
  and pays more. Pick gold unless your drug is covered better on silver."

## Case 3 — Early-retiree couple just over the cliff
- **State**: ages 62/63, MAGI $92,000 (pension + IRA withdrawals), benchmark (couple)
  $2,400/mo.
- **Math**: `cliff --magi 92000 --size 2 --benchmark-monthly 2400` → 425% FPL; need to cut
  MAGI by **$5,441**; at MAGI $86,000 the APTC is **$1,668/mo = $20,011/yr**.
- **Levers**: switch $5,500 of withdrawals to Roth/cash savings (Roth withdrawals and
  return-of-basis don't count); or pick bronze plans and fund HSAs ($9,000 family + $1,000
  catch-up each, if each has an HSA). Avoid Roth conversions this year.
- **Explain**: "Cutting your taxable income by about $5,500 is worth $20,000 in premium
  help. Here are three ways to do it." Re-check reconciliation risk: with no repayment
  cap, ending the year at $87,000 would mean repaying everything.

## Case 4 — ICHRA, affordable
- **State**: 30, single, MAGI $48,000, LCS self-only $520, allowance $300.
- **Math**: `ichra` → net LCS $220 vs threshold $408.80 → **affordable**; PTC barred.
- **Answer**: use the allowance. Look off-exchange to pay any balance pre-tax via the
  employer's cafeteria plan (if offered). With $300/mo, a bronze plan may be fully covered;
  compare against a silver/gold where the balance is small.

## Case 5 — ICHRA, unaffordable → opt out
- **State**: 58, single, MAGI $40,000, LCS self-only $600, allowance $200; benchmark $640.
- **Math**: `ichra` → net $400 > threshold $340.67 → **unaffordable**. `ptc` → 250.6% FPL,
  APTC **$351/mo** (vs $200 allowance).
- **Answer**: decline the ICHRA (in writing, by the deadline) and take PTC: about
  **$1,800/yr more help**. Note: just over 250% FPL — a ~$100 MAGI reduction (traditional
  IRA) would unlock CSR 73, minor value.

## Case 6 — Family glitch fix: employee on employer plan, family on marketplace
- **State**: family of 4, MAGI $70,000. Employer: self-only $150/mo, family $900/mo.
- **Math**: `employer` → threshold $596/mo: employee affordable (blocked), family members
  **not** (family premium $900 > $596). PTC for spouse + 2 kids with a $1,300 benchmark:
  **$878/mo**.
- **Options**: (a) employer family $900/mo pre-tax, one deductible; (b) employee-only
  $150 + marketplace for 3 (net ≈ $422/mo if at benchmark) = ~$572/mo, two deductibles and
  two networks; (c) kids may qualify for **CHIP** at 212% FPL in many states → check first.
- **Explain**: savings vs the hassle of two plans; check that the family's doctors are in
  both networks; model the two-deductible worst case.

## Case 7 — Family of 4 expecting a baby, 227% FPL
- **State**: MAGI $75,000, benchmark (4) $2,100, pregnancy in a state without a pregnancy
  SEP (so this is the OE decision).
- **Math**: APTC **$1,612/mo**, CSR 73. Check Medicaid/CHIP pregnancy eligibility for mom
  (often ~200%+ FPL; household size counts the unborn child in Medicaid rules, making
  income % lower).
- **Plan choice**: likely MOOP year → minimize premium + MOOP with the chosen hospital in
  network. The baby is a new member (birth SEP, add within the window); embedded
  deductibles mean the baby's NICU/facility bill has its own deductible.
- **Explain**: "Expect to hit your out-of-pocket max this year; that makes the plan with
  the lowest premium + max the winner, as long as your hospital is in it."

## Case 8 — Single, 55, above 400% FPL
- **State**: MAGI $90,000 (W-2), no employer coverage offer (contractor).
- **Gate result**: no PTC (564% FPL). Off-exchange sweep: unloaded off-exchange silver or
  bronze + HSA. MAGI lever to get under $63,840 isn't realistic.
- **Explain**: "No subsidy at your income. The cheapest sensible option is a bronze plan
  with an HSA ($5,500 contributions at 55+, saving about $1,300 in taxes). Gold is worth
  it only if you expect significant care."

## Case 9 — Spouse turning 65, other spouse 61
- **State**: couple, MAGI $70,000. Spouse A turns 65 in May.
- **Gate result**: A enrolls in Medicare Part A/B during the IEP (starts May 1 if signed up
  before the birthday month); drops marketplace coverage; stops HSA contributions 6 months
  earlier if applicable. B stays on marketplace; **PTC recalculated** for a one-person
  coverage unit while household size stays 2 and household income still counts.
- **Traps**: Part B late penalty if A delays; Medigap open enrollment starts with Part B;
  A's marketplace plan must be ended manually (it doesn't end automatically).

## Case 10 — Mixed-status family (2027)
- **State**: parents: one LPR (5+ years), one asylee; two US-citizen children; MAGI $55,000,
  family of 4 → 167% FPL.
- **Gate result**: from 2027 the asylee parent is **not** PTC-eligible (can buy at full
  price or seek state programs). LPR parent: PTC-eligible. Children: likely CHIP/Medicaid
  (income under most states' child limits) → check first.
- **Explain carefully**: apply for everyone eligible; the asylee parent doesn't need to
  provide anything beyond what's needed; under proposed IRS rules the ineligible parent's
  premium may be excluded from the PTC computation.
