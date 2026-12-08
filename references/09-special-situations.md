# 09 — Special-Situation Playbooks

Each playbook: **trigger → what to collect → what to compute → what usually wins →
traps.** SKILL.md branch triggers point here. Combine playbooks when several apply.

---

## P1. ICHRA / CHOICE arrangement (employee with an allowance)
- **Collect**: allowance letter (monthly amount by tier), whether it covers family, plan
  year, whether the employer offers a cafeteria plan for pre-tax balance, whether the
  employer limits to on- or off-exchange, the ICHRA notice (sent ≥90 days before the plan
  year or at hire). Household MAGI and size.
- **Compute**: `aca_math.py ichra` (affordability test uses the employee's *self-only*
  lowest-cost silver in their rating area minus the self-only allowance, vs 10.22% of
  household income / 12; no family-glitch fix). Marketplace API `/households/ichra`.
- **Branches**:
  - Affordable → PTC barred for everyone offered the ICHRA. Use the allowance; consider
    off-exchange + pre-tax balance.
  - Unaffordable → choose: accept ICHRA (no PTC) or **opt out** and take PTC. Compare both.
    Accepting an unaffordable ICHRA still bars PTC.
- **Must enroll** in individual coverage (marketplace or off-exchange ACA plan, or
  Medicare) and attest/prove it; STLDI, HCSMs and indemnity plans don't qualify.
- **SEP**: newly gaining an ICHRA is a qualifying event (60 days; can apply before).
- **Traps**: allowance unused → forfeited; age-based allowances; the employer can't
  recommend specific carriers; on-exchange balance is post-tax.

## P2. Self-employed / gig / variable income
- Estimate MAGI as net self-employment income (Schedule C after expenses) minus half SE
  tax, SE health insurance deduction (circular — use the IRS Pub 974 iterative method),
  SEP-IRA/Solo 401(k), HSA.
- Use `aca_math.py cliff` and model ±25% income. Report changes mid-year.
- Two-spouse LLC small-group option only in TX, LA, SC (`08`).
- If income may fall under 100% FPL in an expansion state → Medicaid (monthly income).

## P3. Early retiree (under 65)
- Highest-leverage case for MAGI management: retirees control taxable income (Roth vs
  traditional withdrawals, capital gains timing, Roth conversions push MAGI up).
- Social Security (all of it, including non-taxable) counts in MAGI.
- Bridge options: COBRA up to 18 months, retiree coverage, marketplace with PTC.
- Watch the 400% cliff; for a couple, 400% FPL = $86,560 (2026 FPL for 2027 coverage).
- Plan Medicare at 65 (`P4`).

## P4. Turning 65 / Medicare transitions
- **Initial enrollment period**: 7 months around the 65th birthday month. Sign up for Part
  B (and D) then unless covered by **active employment** group coverage (20+ employees).
- Marketplace coverage is **not** employer coverage: no special enrollment period for
  Part B later; late penalty 10% per 12 months, lifelong. End marketplace coverage when
  Medicare starts (no PTC once eligible for premium-free Part A).
- COBRA and retiree coverage don't protect from Part B penalties.
- Medigap vs Medicare Advantage: Medigap guaranteed issue window = 6 months from Part B
  start (state exceptions: NY, CT year-round; others have birthday rules). MA has a $9,850
  in-network MOOP (2027) and networks; Part D OOP cap $2,400 (2027).
- Stop HSA contributions 6 months before Medicare (retroactive Part A).
- Younger spouse still needs own coverage → marketplace (household income still counts).
- Medicare Savings Programs / Extra Help for low income.

## P5. Pregnancy / planning a baby
- Choose **hospital first** (the on-call OB may deliver), then OB, then plan.
- Coverage: pregnancy is not a pre-existing-condition issue for ACA plans. Pregnancy is
  an SEP only in CO, CT, DC, IL, ME, MD, NJ, NY, RI, VT, VA. Birth is an SEP everywhere
  (coverage can be retro to birth). Medicaid/CHIP pregnancy income limits are higher (often
  ~200%+ FPL) and 12-month postpartum coverage is available in nearly all states.
- Model: prenatal + delivery (vaginal and C-section) + anesthesia + baby facility +
  pediatrician + NICU risk; from 2027 the OB global package splits into 4 billed pieces.
  Usually ends at or near MOOP for mom; the baby has separate cost-sharing.
- Add the newborn within 30 days (60 on many exchanges). Coordinate if parents have two
  plans (birthday rule).
- If expecting to hit MOOP: pick lowest (premium + MOOP) with the right hospital.
- Fixed indemnity bought before conception may pay (12-month pre-existing lookback).

## P6. High utilizer / chronic / specialty drugs / cancer
- Treat MOOP as certain: minimize premium + MOOP among plans that keep the care team.
- Network: academic center/NCI center access; specialty pharmacy rules; accumulator ban
  status in the state; PA renewals.
- Look at plans whose drug benefit covers the specialty drug at a lower tier; check
  manufacturer assistance + accumulator interaction.
- Off-cycle: plan to switch only at OE; mid-year switch resets accumulators.
- Consider whether employer/spouse plan with a lower MOOP exists.

## P7. Behavioral health
- Verify every therapist/psychiatrist individually; mental health directories are the least
  accurate. Look at PPO out-of-network benefits (superbills), telehealth networks, and
  copay vs deductible for therapy visits (weekly therapy = 50 visits).
- Parity law applies; document network-inadequacy (request a single-case agreement).

## P8. Job loss / COBRA
- Compare: COBRA (102% of full premium; same network/deductible progress), marketplace
  with PTC on projected *annual* income (often much lower now), Medicaid (based on current
  monthly income), spouse's employer plan (loss of coverage opens a special enrollment window there:
  usually **30 days** for employer plans, vs 60 days for the marketplace).
- COBRA free-option strategy (elect within 60 days only if something happens).
- Severance and unemployment count as income; some 401(k) withdrawals do too.
- Loss of coverage SEP: 60 days after (and 60 days before) for marketplace.

## P9. Life events checklist
| Event | SEP? | Do this |
|---|---|---|
| Marriage | Yes (one spouse needs prior coverage in many cases) | Recompute household + income; compare employer family options |
| Divorce | Loss of coverage SEP if it ends coverage | New household; allocate APTC on taxes (Form 8962 allocation) |
| Birth/adoption | Yes, retro | Add within window; recompute |
| Move | Yes (prior coverage required in most cases) | New rating area/state; deductible resets |
| Income change | Report; may open SEP if newly eligible for APTC/CSR (rules vary) | Recompute APTC; avoid reconciliation |
| Gaining citizenship/lawful status | Yes | Recheck PTC eligibility (2027 rules) |
| Release from incarceration | Yes | Medicaid often |
| Death in household | Yes for survivors losing coverage | |

## P10. Immigrant households (2027 rules)
- PTC only for citizens/nationals, LPRs, Cuban/Haitian entrants, COFA migrants. Others
  lawfully present can buy at full price; DACA excluded; undocumented: off-exchange only.
- Mixed-status: apply for eligible members; ineligible members don't need to give status
  or SSN; proposed IRS rules (REG-101576-26) would exclude ineligible members' premiums
  from PTC.
- Emergency Medicaid, state-funded programs (CA, IL, NY, WA, CO OmniSalud, etc.), community
  health centers (sliding scale) for those without access.
- Public charge: ACA subsidies and most health programs are not counted (verify current
  policy).

## P11. Near the 400% FPL cliff
- `aca_math.py cliff`; levers: pre-tax 401(k)/403(b), traditional IRA, HSA, SEP-IRA,
  deferring income, harvesting losses. Show the PTC gained per dollar of MAGI reduction.
- If can't get under: off-exchange silver, bronze + HSA, ICHRA/spouse alternatives.

## P12. Below 138% FPL / coverage gap
- Expansion states: Medicaid (monthly income; work requirements from 2027 for expansion
  adults 19–64 with exemptions; 6-month redeterminations).
- Non-expansion states (AL, FL, GA*, KS, MS, SC, TN, TX, WY; WI covers to 100%): <100% FPL
  = gap. Options: projected income ≥100% (honest projection counts), community health
  centers, hospital charity care, state programs, Georgia Pathways.

## P13. Young adults (18–30) and students
- Stay on a parent's plan to 26 (compare cost to parent vs own subsidized plan; own plan
  uses the young adult's own tax household only if not claimed as a dependent).
- Catastrophic plans under 30 (no APTC; usually only good if unsubsidized).
- Student health plans (may be required by school; check waiver rules) vs Medicaid/marketplace.
- Out-of-state college: network access in the school's area.

## P14. Multi-state households / frequent movers / snowbirds
- Coverage follows the primary residence; individual plans are state-specific.
- PPO with national network or BlueCard; or split coverage: a household member who lives
  in another state (e.g., a student at college) can often be enrolled in a separate plan
  where they live, still in the same tax household for PTC. Check the exchange's rules.
- Medicare: Original Medicare + Medigap travels best.

## P15. Small-business owner choosing for themselves (not group brokerage)
- Compare: own ICHRA/QSEHRA (owners of C-corps can participate; S-corp >2% owners
  and sole proprietors can't use their own ICHRA/QSEHRA as an employee), self-employed
  health insurance deduction, small-group plan (needs a non-owner employee except TX, LA, SC
  two-spouse rule).

## P16. Disability / SSDI waiting period
- 24-month Medicare waiting period after SSDI entitlement (none for ALS, ESRD different).
- Bridge with marketplace PTC or Medicaid (SSI → Medicaid in most states).
- Retroactive SSDI back pay can spike MAGI; lump-sum Social Security can use the IRS
  lump-sum election to reduce the taxable part. Report the change and model reconciliation.
