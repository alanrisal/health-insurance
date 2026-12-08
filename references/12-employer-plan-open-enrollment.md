# 12 — Choosing Within an Employer's Open Enrollment

For employees picking among their employer's options (and deciding whether to use a
spouse's plan or the marketplace instead). Not group brokerage advice: this is the
employee's side of the table.

---

## 1. What to collect

- Every medical option's SBC: deductible (embedded?), MOOP, copays, coinsurance, Rx tiers,
  network name, HSA eligibility.
- Employee cost per paycheck for each tier (employee, +spouse, +child(ren), family) and
  number of paychecks per year.
- Employer HSA/HRA contributions (seed money, match, wellness-earned dollars).
- Surcharges: spousal (if spouse has access to own employer coverage), tobacco.
- Plan year dates (calendar or not), FSA/HSA rules, carryover/grace period.
- Spouse's employer options (same data) and whether marketplace PTC would be available
  (only if the employer offer is unaffordable: `aca_math.py employer`).

## 2. Core comparisons

**Annual cost = employee premium (pre-tax) − employer HSA/HRA money − tax savings on
your own HSA contribution + expected out-of-pocket.** Run the same scenarios as `06`.

- **HDHP + HSA vs PPO**: employer HSA seed money often closes most of the gap. The HDHP
  wins for low/moderate users; for high users compare (premium + MOOP − HSA seed).
  Check whether the HDHP has the same network.
- **Payroll HSA contributions save FICA (7.65%)** in addition to income tax; marketplace
  HSA contributions don't.
- **Narrow-network/"value" options**: often good if your doctors are in them; verify (`07`).
- **Coverage tier split**: cover the kids on one parent's plan and each adult on their own
  employer's employee-only tier; compare every combination (employee+spouse on A,
  kids on B, CHIP for kids, marketplace for family members when the family offer is
  unaffordable under the family-glitch fix).
- **Spousal surcharge** ($50–$150/month typical): often makes splitting coverage cheaper.
- **Dual coverage**: rarely worth paying for both; for kids, the birthday rule decides
  primary (parent whose birthday comes first in the calendar year).

## 3. Accounts

| Account | 2027 limit | Key rules |
|---|---|---|
| HSA | $4,500 / $9,000 (+$1,000 55+) | Needs HSA-eligible coverage; yours forever; investable |
| Health FSA | $3,500 (2027) | Use-it-or-lose-it (carryover up to ~20% of the limit or a 2.5-month grace period if the plan allows); full annual amount available Jan 1; **a general-purpose FSA (yours or your spouse's) blocks HSA contributions** |
| Limited-purpose FSA | Same limit | Dental/vision only; compatible with HSA |
| Dependent care FSA | $7,500 per household (from 2026) | Childcare under 13, elder dependent care; compare with the child care tax credit |
| HRA | Employer-set | Employer money; rules vary; excepted-benefit HRA $2,250 (2027) |

FSA sizing: fund only predictable expenses (known prescriptions, scheduled care, glasses,
orthodontia installments).

## 4. Voluntary benefits (supplemental)

Accident, critical illness, hospital indemnity, cancer policies: commission-heavy, low
payout rates. Worth considering only if (a) the medical plan has a high MOOP and (b) cash
savings can't cover it, and only after maximizing HSA. If already enrolled, **file claims**
after hospital stays, accidents and diagnoses (most holders never claim).
Short/long-term disability insurance is usually more valuable than these.

## 5. Life events at work

- New hire: enrollment window (often 30 days) — miss it and wait for OE.
- Leaving: coverage often ends at month-end; COBRA vs marketplace (`09` P8). FSA balances
  may be forfeited (spend before leaving if you've contributed less than you've used:
  the full annual election is available up front).
- Qualifying events for mid-year changes: 30 days (HIPAA), 60 for Medicaid/CHIP changes.

## 6. When to leave the employer plan for the marketplace

Only possible with PTC if the offer is unaffordable (employee: self-only cost > 10.22% of
household income; family members: family cost > 10.22%) or doesn't meet minimum value.
Otherwise the marketplace is full price, which is still worth checking for
a family with a high family-tier cost, a better network, or an off-exchange plan. Note
that the employer's premium contribution is lost, and marketplace premiums are post-tax.
