# 03 — Subsidy and Income Engine

How premium tax credits (PTC/APTC) and cost-sharing reductions (CSR) are actually
computed, how income is defined, where the cliffs are, and how to legally move a
household across a threshold. Use `scripts/aca_math.py` for every number.

**Status for plan year 2027**: The pandemic-era "enhanced" credits expired after 2025.
The House passed a 3-year extension in January 2026; the Senate didn't act. Original-ACA
rules apply: the 2027 applicable percentages run 2.15%–10.22%, and **there is no PTC above
400% FPL**. A new Congress seated in January 2027 may revisit this. If a retroactive or
mid-year change passes, re-run everything (and watch for an SEP the exchange may open).

---

## 1. The formula

```
PTC (monthly) = max(0, Benchmark premium − Expected contribution)
Benchmark premium   = second-lowest-cost silver plan (SLCSP) for the household's
                      coverage members, in their rating area, for that month
Expected contribution = MAGI × applicable percentage ÷ 12
Applicable percentage = from the IRS table, interpolated by % of FPL
Net premium for any plan = max(0, plan premium − PTC)  [tobacco surcharge excluded]
```

**Consequences that matter in practice:**
1. The PTC is a **fixed dollar amount** determined by the benchmark, not by the plan you
   pick. Buy a cheaper plan and you keep all the savings. Buy a pricier one and you pay
   the whole difference.
2. Because the PTC is pegged to *silver* prices, anything that inflates silver premiums
   (silver loading, below) makes bronze and gold relatively cheap for subsidized buyers.
3. Older enrollees get much bigger PTCs (age-rated premiums, income-based contribution).
   A 62-year-old at 300% FPL may get 3× the PTC of a 27-year-old at the same income.
4. If the PTC exceeds the premium of a plan, the excess is lost (the **$0 premium plan**).
   Tobacco surcharges are never covered.
5. PTC can't be used on catastrophic plans, off-exchange plans or stand-alone dental (the
   pediatric dental EHB portion can count in some cases).

### 2027 applicable percentage table (Rev. Proc. 2026-26, verified)
| Household income (% FPL) | Initial % | Final % |
|---|---|---|
| < 133% | 2.15% | 2.15% |
| 133% – < 150% | 3.23% | 4.30% |
| 150% – < 200% | 4.30% | 6.78% |
| 200% – < 250% | 6.78% | 8.66% |
| 250% – < 300% | 8.66% | 10.22% |
| 300% – 400% | 10.22% | 10.22% |
| > 400% | **no PTC** | |

Linear interpolation within each band.

### FPL used for 2027 coverage: the **2026** HHS guidelines
| Size | 48 states + DC | 100% | 138% | 150% | 200% | 250% | 400% |
|---|---|---|---|---|---|---|---|
| 1 | $15,960 | 15,960 | 22,025 | 23,940 | 31,920 | 39,900 | 63,840 |
| 2 | $21,640 | 21,640 | 29,863 | 32,460 | 43,280 | 54,100 | 86,560 |
| 3 | $27,320 | 27,320 | 37,702 | 40,980 | 54,640 | 68,300 | 109,280 |
| 4 | $33,000 | 33,000 | 45,540 | 49,500 | 66,000 | 82,500 | 132,000 |
| 5 | $38,680 | 38,680 | 53,378 | 58,020 | 77,360 | 96,700 | 154,720 |
| +1 | +$5,680 | | | | | | |
Alaska: $19,950 + $7,100 per extra person. Hawaii: $18,360 + $6,530.
(Medicaid uses the *current* year's guideline, updated each January or spring, not the prior year's.)

---

## 2. Who is in the household (it's the tax return, not the address)

- **Tax household** = the tax filer(s) + everyone they claim as a dependent. Household
  size for FPL = that count, including people who don't need coverage.
- **Coverage family** = members of the tax household who enroll in a QHP and aren't
  eligible for other MEC. Only their premiums feed the benchmark.
- Married couples must **file jointly** to get PTC. Exception: survivors of domestic abuse
  or spousal abandonment may file separately and still claim PTC (up to 3 consecutive years).
- A non-custodial parent who claims the child includes that child; the custodial parent who
  doesn't claim can't. Coordinate before applying.
- Unmarried partners are separate tax households, unless one claims the other as a
  qualifying relative.
- Dependents' income counts only if they're required to file a return.
- Immigrant members ineligible for PTC (see §8) count in household size but their premiums
  are excluded from the benchmark (proposed regs, Oct 2026).

## 3. MAGI: what counts

**MAGI = AGI + tax-exempt interest + non-taxable Social Security benefits + excluded foreign earned income/housing.**

| Counts | Doesn't count | Reduces it |
|---|---|---|
| Wages after pre-tax deductions (box 1 W-2) | SSI | Pre-tax 401(k)/403(b)/457 deferrals (already out of box 1) |
| Net self-employment income | Child support received | Traditional IRA deductible contributions |
| Unemployment compensation | Gifts, inheritances (the principal) | HSA contributions (pre-tax or deducted) |
| Alimony from divorces before 2019 | Loans | Self-employed: ½ SE tax, SEP/solo-401(k) contributions, self-employed health insurance deduction |
| Interest, dividends, capital gains (net) | VA disability, workers' comp | Student loan interest deduction (if eligible) |
| Taxable IRA/401(k) distributions, pensions, **Roth conversions** | Qualified Roth distributions | Educator expenses, certain other above-the-line deductions |
| **All Social Security** (incl. non-taxable part) | Return of basis on asset sale | Business losses, rental losses (subject to rules) |
| Rental and royalty net income | Supplemental Security Income | Capital losses (up to $3,000 against ordinary income) |
| Tax-exempt municipal bond interest | Proceeds of a home sale within the §121 exclusion | |
| Lump-sum Social Security back pay (special election may help) | | |

**Common estimation errors:**
- Using gross pay instead of box-1 wages (pre-tax 401(k)/HSA/§125 premiums aren't in MAGI).
- Forgetting a spouse's side income, a dependent with a filing requirement, or unemployment.
- Ignoring a large one-time capital gain, Roth conversion or retirement withdrawal.
- Self-employed people using gross receipts instead of net profit.

## 4. Cost-sharing reductions (CSR): the hidden upgrade

Only on **silver plans** bought on-exchange, for people with 100–250% FPL who are
PTC-eligible. The plan stays silver-priced but its cost-sharing is upgraded:

| FPL | Silver variant AV | 2027 MOOP cap (self-only) | 2027 standardized design: deductible / MOOP |
|---|---|---|---|
| 100–150% | **94%** (better than platinum) | $4,000 | $0 / $3,500 |
| 150–200% | **87%** (≈ platinum) | $4,000 | $800 / $3,600 |
| 200–250% | **73%** (barely above standard silver) | $9,600 | $2,900 / $9,000 |
| >250% | 70% (standard silver) | $12,000 | $6,400 / $10,300 |

(Family MOOP = 2× self-only. Non-standardized plans vary within these caps.)

- **CSR 94/87 is usually the best value in the market** for those incomes. Picking bronze
  to save $30–$80/month gives up thousands of dollars of protection.
- **CSR 73 is weak**; in many areas bronze ($0 premium + HSA) or gold (via the
  gold-under-silver inversion) beats it. Model it.
- American Indian/Alaska Native members: zero cost-sharing variant (≤300% FPL) on any
  metal; limited cost-sharing variant at any income.
- CSR is not reconciled at tax time. Over-estimating it doesn't produce a tax bill (APTC does).
- Plan IDs end in a variant suffix: `-01` standard, `-02` zero cost-sharing (AI/AN),
  `-03` limited cost-sharing (AI/AN), `-04` 73%, `-05` 87%, `-06` 94%.

## 5. Silver loading and the gold/bronze arbitrage

Since the federal government stopped paying insurers for CSRs in Oct 2017, insurers recoup
CSR costs by raising **silver** premiums ("silver loading"). Some states require "premium
alignment": silver priced to reflect its real value when CSR-heavy, which pushes silver
even higher relative to gold and bronze. Results:
- **Bigger PTCs** (benchmark silver is higher).
- **Gold can be cheaper than silver**: KFF's 2027 national averages for a 40-year-old:
  lowest-cost silver $681, benchmark silver $703, **lowest-cost gold $694**. In ~20 states
  the cheapest gold is under the benchmark at full price (e.g., Arkansas 2027: gold $659 vs.
  benchmark $757).
- **$0-premium bronze** is common for subsidized enrollees, and since 2026 every bronze is
  HSA-eligible.
- **Unsubsidized buyers (>400% FPL) should avoid on-exchange silver** in heavily loaded
  states. Look at gold, bronze, or **off-exchange-only silver priced without the CSR load**
  (states may require insurers to offer these; one study found off-exchange silver 13.5%
  cheaper where CSR loads applied only on-exchange).
- Premium-alignment states include TX, NM, CO (partial), MD, PA (partial), IL, VT, WY, AR,
  WA, and others. Verify for the year.

## 6. Reconciliation: the tax-time truing-up (and the 2026 change)

- APTC paid during the year is reconciled on **Form 8962** using actual MAGI, the actual
  monthly SLCSP (from Form 1095-A) and actual household.
- **From tax year 2026 there is no cap on excess APTC repayment.** (Before, repayment
  for people under 400% FPL was capped at a few hundred to a few thousand dollars.) The
  first returns hit in spring 2027. Someone who estimated $60K and ended at $66K (single,
  above 400% FPL) must repay **every dollar** of APTC received.
- **Below 100% FPL at year end**: if APTC was based on a good-faith estimate of ≥100% FPL,
  the person stays eligible (no repayment for falling below 100%) unless they intentionally
  or recklessly misstated income.
- **Failure to reconcile (FTR)**: not filing an 8962 can cut off APTC. For PY2027, after
  the litigation, FTR is not being used to remove APTC (per KFF's reading of CMS's
  position). Expect it to return; always file.
- **Strategies to manage repayment risk**:
  - Estimate income slightly high and take a refund at tax time, or take less APTC than
    the maximum (you can choose a lower APTC amount on the application).
  - Report income changes within 30 days; APTC adjusts prospectively.
  - Near the 400% cliff, leave a buffer of several thousand dollars or have a MAGI lever
    ready to use before Dec 31 (traditional IRA contributions can be made until the
    April filing deadline; HSA contributions too).
- Marriage, divorce or a new dependent mid-year have special 8962 allocation rules
  (alternative marriage-year calculation can reduce repayment).

## 7. MAGI engineering (legal levers)

For people near a threshold (138%, 150%, 200%, 250% and especially 400%) the value of
lowering MAGI can be enormous. Evaluate each lever as *benefit gained (PTC + CSR + tax
saved)* vs. *its cost or constraint*.

| Lever | Max 2027 | Notes |
|---|---|---|
| HSA contribution | $4,500 self / $9,000 family (+$1,000 at 55+) | Needs an HSA-eligible plan (**every bronze and catastrophic** since 2026, plus HDHPs). Deductible until April 15 of the following year. Triple tax advantage on top of the PTC gain |
| Traditional IRA | IRS 2027 limit (check `13`) | Deductibility limits apply if covered by a workplace plan. Contributions allowed until the filing deadline |
| 401(k)/403(b)/457 deferrals | IRS 2027 limit | Through payroll; adjust before year end |
| SEP-IRA / solo 401(k) | Large for the self-employed | Can be funded after year end (SEP until the return due date) |
| Self-employed health insurance deduction | Premiums paid (net of PTC) | Circular with PTC; IRS iterative method (Rev. Proc. 2014-41) or simplified calculation in tax software |
| Timing | — | Defer a bonus, a sale, a Roth conversion or a business invoice into a year when it does less damage |
| Capital-gain management | — | Harvest losses; avoid realizing large gains in a cliff year; tax-gain harvest in very low-income years (carefully) |
| Business structure | — | S-corp owners: salary vs. distributions both count in MAGI (distributions via K-1), but retirement contributions on salary can shift |
| Charitable giving | No effect | Itemized deductions don't reduce AGI (except QCDs at 70½+, which are excluded from income) |

**The cliff calculation (`scripts/aca_math.py cliff`)**: for a 60-year-old couple at 410%
FPL, PTC lost might be $15,000–$25,000 a year. A $9,000 family HSA contribution (on a
bronze plan) plus IRA contributions that bring MAGI under 400% may be worth far more than
their face value. Show this explicitly.

**Ethics line**: advise only real, legal levers. Never suggest underreporting income,
omitting household members, or fake divorce/separation. Estimates must be made in good faith.

## 8. Immigration status and the PTC (2026 and 2027 changes)

| Status | Buy on-exchange? | PTC 2026 | PTC 2027 | Medicaid |
|---|---|---|---|---|
| U.S. citizen / national | Yes | Yes | Yes | Yes if eligible |
| Lawful permanent resident (green card) | Yes | Yes (but not if <100% FPL and in the 5-year Medicaid bar) | Yes | 5-year bar for many (state options for kids/pregnancy) |
| Cuban/Haitian entrant; COFA migrants | Yes | Yes | Yes | Varies |
| Refugee, asylee, TPS, work/student visa holder, parolee, others lawfully present | Yes | Yes (not <100% FPL) | **No** (from Jan 1, 2027) | Refugees/asylees eligible for Medicaid; others vary |
| DACA recipients | **No** (excluded again by the 2025 rule) | — | — | Varies by state funding |
| Undocumented | **No** (can buy off-exchange) | — | — | Emergency Medicaid only; some state-funded programs |

- Mixed-status households: apply only for eligible members. Ineligible members count in
  household size for FPL but their premiums don't enter the PTC calculation.
- Data-matching issues (DMIs) on immigration documents are common; upload documents early
  (usually a 90-day window, extendable).

## 9. Exchange application details that change the money

- **Choose your APTC amount**: you can take all, some or none of it in advance.
- **Report changes within 30 days**: income, household, address, other coverage offers.
- **Household members with an employer offer**: the application asks about job-based
  coverage for each member. Answer accurately; the affordability test is applied per person.
- **Income DMI**: if the stated income is much lower than IRS/Equifax data, the exchange
  asks for documents. Not responding means APTC is adjusted or ended. (Several 2025 rule
  verification provisions were vacated or not implemented for 2027; the OBBBA pre-enrollment
  verification starts with PY2028.)
- **Income-based SEP**: the old monthly SEP for people under 150% FPL was ended (the 2025
  rule) and OBBBA bars PTC for people who enroll through an income-based SEP. Don't count
  on it.

## 10. Quick decision heuristics by income band (subsidized buyers)

| Band | Default play | Check before finalizing |
|---|---|---|
| < 100% FPL, expansion state | Medicaid | Monthly income; work requirements (2027) |
| < 100% FPL, non-expansion | Coverage gap. See `09` | Is a good-faith projection ≥100% reasonable? Pregnancy, kids, disability categories |
| 100–138%, expansion state | Medicaid (adults) | Monthly vs. annual timing; lawfully present immigrants under the 5-year bar may not get Medicaid or PTC |
| 100–150% | **Silver CSR-94** (often $0–$40/month) | Network/drug fit; bronze only if silver networks exclude must-haves |
| 150–200% | **Silver CSR-87** | Same |
| 200–250% | Compare CSR-73 silver vs. $0 bronze + HSA vs. gold (inversion) | Usage scenarios decide |
| 250–400% | Compare bronze (HSA) vs. gold vs. silver on total cost | Near 400%: cliff buffer, MAGI levers |
| > 400% | No PTC. Off-exchange unloaded silver, gold, bronze + HSA; ICHRA or employer options; age 50+ may face $1,000+/month | MAGI levers worth thousands; non-ACA options labeled honestly |
