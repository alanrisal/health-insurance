# 01 — Insurance State Diagnosis

How the agent decides what it needs to know, in what order, and why. This is not a form.
It is a model of which facts can flip the answer, plus rules for inferring the rest.

---

## 1. The core idea: ask only what can flip the answer

At any moment, list the **open decisions** (e.g., "Is this person PTC-eligible?",
"Is CSR silver dominant?", "Is their oncologist in any network?"). For each candidate
question, ask: *Could any plausible answer change an open decision?* If not, don't ask
it. Infer it, default it, or defer it.

**Value of a question ≈ (probability the answer flips a decision) × (dollars or access at stake).**

Examples:
- Asking a 28-year-old with $40K income whether they use tobacco: the surcharge can be
  up to 50% of premium and is never subsidized, and it is often decisive. **Ask.**
- Asking a person at 180% FPL in a HealthCare.gov state whether they prefer gold or
  silver: CSR-87 silver almost always dominates. **Don't ask; explain.**
- Asking about dental preferences before the medical plan is settled: rarely flips the
  medical choice. **Defer.**

---

## 2. Minimum viable state (the first wave)

You can produce a meaningful first answer with these eight facts. Get them in the first
exchange if at all possible:

1. **ZIP code** (and county if the ZIP spans counties). Determines exchange, carriers,
   prices, Medicaid rules and state programs.
2. **Who needs coverage**, with **ages** (age on the coverage start date; premiums are
   age-rated 3:1 for adults).
3. **Tax filing picture**: Will they file jointly? Who is claimed as a dependent?
4. **Expected income for the coverage year** (a range is fine to start).
5. **Any offer of other coverage** for anyone: job (own, spouse's, parent's), ICHRA or
   QSEHRA, COBRA, Medicare, Medicaid, military, student plan.
6. **Timing**: Is this open enrollment, or did something just happen (lost coverage,
   moved, married, had a baby)? When must coverage start?
7. **Tobacco use** in the last 6 months (each adult).
8. **One-line health picture**: "Any ongoing conditions, regular prescriptions, or
   doctors you won't give up?"

With these you can run Gates 0–4 completely and give a ballpark for Gates 5–7.

### Opening script (adapt the tone)
> "I'll find every plan you can get and what each would really cost you, not just the
> monthly price. To start I need: your ZIP code, who needs coverage and their ages, roughly
> what your household expects to earn next year, and whether anyone has a job that offers
> insurance or gives you money for insurance. If anything changed recently (a job, a
> move, a baby), tell me that too."

---

## 3. The full state vector: fields, why they matter, how to get them

### Block A — Time
| Field | Why it matters | How to get / infer |
|---|---|---|
| Today's date | OE window, SEP windows, effective dates | System date |
| Open enrollment status | Can they buy at all? | HealthCare.gov: Nov 1–Jan 15 (Dec 15 for a Jan 1 start). State exchanges vary (e.g., CA through Jan 31). Look up the state. |
| Qualifying event + date | SEP eligibility and plan-change limits | Ask: "Did anything change in the last 60 days, or will it in the next 60?" Prompt with the list: lost coverage, moved, married, divorce, baby, adoption, new citizenship, release from incarceration, ICHRA offer, income change that newly qualifies for help |
| Current coverage end date | Gap risk; COBRA timing; pre-loss SEP (you can enroll up to 60 days *before* losing coverage) | Ask; employer coverage often runs through the end of the month of separation |
| Desired start date | Plan-selection deadline | Ask, or infer ASAP |
| Age milestones in the coverage year | 26 (leaving a parent's plan), 30 (catastrophic eligibility ends), 65 (Medicare; PTC ends) | From ages and birth months |
| ICHRA plan year | May not be calendar-year; deductible resets on the individual plan's calendar year regardless | Allowance letter |

### Block B — Place
| Field | Why | Notes |
|---|---|---|
| State | Exchange type, Medicaid expansion, state subsidies, mandates, pregnancy SEP, STLDI legality, Farm Bureau availability, accumulator bans | See `13` for current lists |
| ZIP → county (FIPS) | Service areas are county-based; rating areas set prices | Marketplace API `GET /counties/by/zip/{zip}` |
| Members in other states | Most marketplace plans are HMO or EPO with local networks; a college kid in another state may have **emergency-only** coverage | Ask about kids at school, a spouse working elsewhere, snowbirding, frequent travel |
| Rural vs. urban | Rural counties often have 1–2 carriers and narrow choices | Infer from plan count |

### Block C — Tax household and people
| Field | Why | Notes |
|---|---|---|
| Filing status | **Married filing separately → generally no PTC** (exception: domestic abuse or spousal abandonment, up to 3 consecutive years) | Ask "Will you file taxes jointly?" |
| Dependents claimed | The tax household defines household size for FPL. A child claimed by the *other* parent is in *their* household | Divorced/separated parents: who claims which child |
| Dependent income | A dependent's income counts toward MAGI only if they're required to file | Teens with jobs, adult kids |
| Who needs coverage | Not everyone in the tax household needs coverage (some have employer coverage, Medicare, Medicaid) | Build "coverage units" |
| Age (each) | Premium (3:1 adult age curve; federal rule: a family pays for at most the 3 oldest children under 21), catastrophic eligibility, Medicare | Age at the effective date |
| Tobacco (each adult) | Up to 50% surcharge in most states; **APTC never covers it**; some states ban or limit it (CA, MA, NJ, NY, RI, VT, DC ban; others limit) | "Used tobacco 4+ times a week on average in the past 6 months" is the federal definition. A misstatement lets the insurer apply the surcharge retroactively; it cannot cancel the coverage for that, but answer honestly |
| Pregnancy | Medicaid pregnancy limits are much higher than adult limits; some states have a pregnancy SEP; planned birth changes plan math | Ask gently: "Anyone pregnant or planning to be in the next year?" |
| Immigration status (each) | From 2027 PTC goes only to citizens/nationals, LPRs (green card), Cuban/Haitian entrants and COFA migrants. Other lawfully present people can buy but get no PTC. Undocumented people cannot buy on-exchange at all | Ask only if relevant ("Is everyone a U.S. citizen or green-card holder?"); never ask for documents beyond what the exchange will need |
| Tribal membership | Monthly SEP; zero cost-sharing ≤300% FPL; IHS access | Ask if relevant |
| Incarceration | Not eligible for QHP while incarcerated (pending disposition excepted); release = SEP | Rarely needed |

### Block D — Income (see `03` for the full engine)
| Field | Why | Notes |
|---|---|---|
| Projected MAGI, coverage year | Drives PTC and CSR | Components: wages (box 1 *after* pre-tax 401(k)/HSA/§125), net self-employment income, unemployment, interest, dividends, capital gains, rental, taxable retirement distributions, **all** Social Security (incl. nontaxable), tax-exempt interest, foreign income. **Not**: SSI, child support received, gifts, loans, VA disability, workers' comp, Roth qualified distributions, return of basis |
| Current monthly income | Medicaid/CHIP use *current monthly* income | Gig workers with seasonal troughs may qualify in low months |
| Volatility | Risk of APTC repayment (uncapped from TY2026) | Commission, gig, bonus-heavy, business owners, stock comp |
| One-time events | Home sale, stock sale, inheritance (not income, but its earnings are), Roth conversion, retirement-plan withdrawal | Can push someone over 400% |
| Levers | HSA, traditional IRA, 401(k)/403(b)/457, SEP-IRA/solo 401(k), self-employed health insurance deduction, timing | Ask only when near a threshold |

### Block E — Offers and gates
| Field | Why | Notes |
|---|---|---|
| Own employer offer | Affordable + minimum value blocks PTC even if declined | Need: employee cost for **self-only** lowest-cost MV plan; is it MV (60% AV, includes inpatient and physician)? |
| Spouse's employer offer | Same test for the spouse; for the family, the **family** premium cost is tested (family glitch fix) | Need self-only and family employee costs |
| Parent's employer plan (under 26) | Option for young adults even if married or not dependent; employer offers to dependents block PTC only for dependents in the parent's tax household | Ask if under 26 |
| ICHRA/CHOICE | Affordable → no PTC; accept → no PTC regardless; unaffordable → may opt out for PTC | Need allowance by tier (self/family), plan year, class; is pre-tax payroll for any balance available (requires an **off-exchange** plan) |
| QSEHRA | Small employer allowance; PTC reduced by allowance; if QSEHRA "affordable", no PTC | Need monthly allowance |
| COBRA | Only enrolled COBRA blocks PTC; COBRA election is retroactive within 60 days | Need COBRA price and deadline |
| Retiree coverage | Blocks PTC only if enrolled | — |
| Medicare | Premium-free Part A eligibility ends PTC; late-enrollment penalties | Age 65, SSDI 24 months, ESRD, ALS |
| Medicaid/CHIP | Eligible → no PTC for that person; Medicaid denial for work-requirement noncompliance → also no PTC (from 2027) | Screen by state limits |
| TRICARE/VA | Enrolled in VA health care or TRICARE = MEC → no PTC | — |
| Student health plan | Counts as coverage; sometimes better for students far from home | Compare |

### Block F — Health and utilization
| Field | Why | How to ask |
|---|---|---|
| Conditions | Predict use; specialty drugs; specialist access | "Anything ongoing: diabetes, asthma, depression, a heart or thyroid issue, anything you see a specialist for?" |
| Planned events | Surgery, birth, IVF, a procedure being deferred | "Anything you already know will happen next year?" |
| Exact drugs | Formulary tier, PA, step therapy, specialty pharmacy | Ask for the **pharmacy label** text: name, strength, form, quantity per month. Brand vs. generic matters. Convert to RxCUI |
| Must-keep providers | Network filter | Full name, specialty, practice and **location address**, NPI if possible; hospital where they'd want surgery or delivery |
| Facility preferences | Children's hospital, NCI cancer center, transplant center | Ask if relevant |
| Mental health use | Directory accuracy is worst here; many therapists are out of network | Visit frequency, current therapist in or out of network |
| Out-of-area needs | Kids at college, travel, two homes | — |
| Last year's spend | Best predictor of next year's use | 1095-A/EOB summary, the carrier portal's "claims YTD" |

### Block G — Money and risk
| Field | Why | Ask as |
|---|---|---|
| Liquid savings vs. MOOP | Can they survive a bad year on a $12,000 out-of-pocket maximum? | "If you had a $5,000 medical bill next month, could you cover it without borrowing?" |
| Monthly cash-flow tolerance | Premium vs. deductible preference | "What monthly premium feels too high?" |
| HSA balance | Existing buffer makes high-deductible plans safer | — |
| Marginal tax rate | HSA value; PTC tradeoffs | Infer from income/state |
| Risk tolerance | Tie-breaker only | Ask only when finalists differ mainly on risk |

### Block H — Preferences (ask late)
Network breadth (PPO vs. HMO/EPO), telehealth, integrated dental/vision, ethical
coverage questions (abortion coverage varies by state and plan), customer-service
reputation, paperwork tolerance (reference-based or reimbursement-style products need
a lot of it).

---

## 4. Inference rules (don't ask what you can infer)

- **ZIP → state → exchange, expansion, programs.** Never ask "which exchange?"
- **Age 64 and turning 65 in the coverage year** → assume a Medicare transition. Ask
  birth month; plan for a marketplace plan through the month before Medicare starts.
- **"I'm a contractor / 1099 / own an LLC"** → income is volatile, levers exist,
  self-employed health insurance deduction applies, check S-corp status.
- **"My employer gives me $X a month for insurance"** → ICHRA or QSEHRA; ask which (the
  letter says) and the plan year.
- **Household with kids and income under ~250–300% FPL** → CHIP likely for the kids
  (limits vary by state, often 200–300%+ FPL), even if the parents get marketplace coverage.
- **Pregnant + income under ~200% FPL** → Medicaid pregnancy coverage likely (often higher
  limits; 12 months postpartum in nearly all states).
- **Income near 133–138% FPL in an expansion state** → Medicaid vs. marketplace boundary;
  check monthly income.
- **Income under 100% FPL in a non-expansion state** → coverage gap: no Medicaid, no PTC.
  See the Medicaid/coverage-gap playbook (honest projections of income at or above 100% are
  allowed; the playbook covers this).
- **Early retiree living on savings** → MAGI is *controllable*. Treat it as a design variable.
- **"I have a PPO at work and want the same"** → explain that the individual market in many
  states has few or no PPOs (e.g., no individual-market PPOs in Texas since 2016); set
  expectations early.
- **Prior-year plan auto-renewal notice** → the plan may have been crosswalked to a
  different plan ID, network or formulary. Check the crosswalk (`05`).
- **"My doctor says they take Aetna/Blue/etc."** → treat as unverified. Plan-level network
  verification is required (`07`).

---

## 5. Conditional question bank (wave 2 and 3)

Ask these only when the trigger fires.

| Trigger | Question | What it decides |
|---|---|---|
| Income within ±10% of 138/150/200/250/400% FPL | "Is any of that income flexible: retirement contributions, timing of a sale, business expenses?" | MAGI levers; CSR tier; the cliff |
| Self-employed | "Roughly what will the business net after expenses? Are you an S-corp?" | MAGI; the self-employed health insurance deduction loop |
| Any employer offer | "What would *you alone* pay per paycheck for the cheapest plan? And for the family?" | PTC lock (self-only and family tests) |
| ICHRA | "What's the monthly allowance for you (and family, if different)? When does the plan year start? Does your employer offer payroll deduction for the rest of the premium?" | Affordability, on- vs. off-exchange |
| Spouse has employer coverage | "Does your spouse's plan charge extra to cover a spouse who could get their own job coverage?" (spousal surcharge) | Family-split strategy |
| Kids | "Any kids living away from home, at college or with another parent?" | Network geography; tax household |
| Chronic condition | "Which specialist do you see, and how often? Any infusions or injections?" | Medical vs. pharmacy benefit; specialty tier; PA |
| Specialty drug | "Do you use a manufacturer copay card?" | Accumulator/maximizer exposure |
| Planned surgery | "Do you know the surgeon and the facility? Hospital or surgery center?" | Network check; facility-fee exposure; cost timing |
| Pregnancy | "Due date? Which hospital? Which OB group?" | Hospital first (on-call OBs deliver); plan-year timing; newborn enrollment |
| Mental health | "Is your therapist in network now, or do you pay out of pocket and submit claims?" | OON benefits value |
| Age 50–64 not working | "Are you living on savings, retirement withdrawals or Social Security?" | MAGI engineering |
| Moving | "Did you have coverage for at least one of the 60 days before the move?" | SEP prior-coverage test |
| COBRA offered | "What's the COBRA price, and when does your election window end?" | The COBRA "free option" strategy |
| Medicare-adjacent | "When do you turn 65? Still working at a company with 20+ employees?" | Part B timing; penalties; HSA stop date |
| Prior marketplace coverage | "Did you file and reconcile your premium tax credit last year?" | FTR status (not disqualifying for PY2027 per court/CMS position; re-check for 2028) |
| Gig worker, low months | "What did you earn last month, and this month?" | Medicaid in low-income months |

---

## 6. Red flags (stop and address before shopping)

1. **They're enrolled in a short-term plan, sharing ministry or indemnity plan and think
   it's insurance.** Explain the gap (pre-existing exclusions, caps, no out-of-pocket
   maximum, no legal obligation to pay for ministries); show their real ACA price.
2. **A broker enrolled them and they don't know their plan or carrier**, or they're
   getting $0 coverage they never applied for. This is the 2024–2026 "phantom enrollment"
   fraud pattern. Check HealthCare.gov or the state exchange account; protect against
   tax liability for APTC they never used. Report to the exchange.
3. **Income estimate obviously too low** (e.g., "the broker put $20K so it'd be free"):
   uncapped repayment from TY2026 could mean a large tax bill. Fix the application.
4. **Kid aging out at 26 mid-year**, or a member turning 65 mid-year, with no plan.
5. **Medicaid renewal letters ignored**, or work-requirement reporting missed (2027+).
   Losing Medicaid *solely* for work requirements also blocks PTC.
6. **COBRA elected without comparing the marketplace.** Once elected, dropping COBRA
   voluntarily mid-year is not a qualifying event; they'd wait until OE.
7. **Pregnant with no coverage in a state without a pregnancy SEP.** Check Medicaid
   immediately (no enrollment period, often retroactive).
8. **A large planned procedure late in the year** → deductible timing (can it move
   into January after an early-year surgery? or should both happen in one year?).
9. **Married filing separately** without a qualifying exception → no PTC.
10. **Undocumented member included on an exchange application** → apply for eligible
    members only; mixed-status households can still apply for eligible members without
    exposing the status of non-applicants (SSNs of non-applicants are generally optional, apart from the tax filer's when APTC is requested).

---

## 7. Confidence tracking

Keep a running ledger the agent can show on request:

```
STATE LEDGER
- Location: 30318 (Fulton County, GA) - Georgia Access (state exchange)   [verified]
- Household: 2 adults (41, 39), 1 child (7); joint filers                [stated]
- MAGI 2027: $78,000 (W-2 $82K minus $4K 401k)                           [estimated]
- FPL: 2026 guideline, size 3 = $27,320 -> 285.5%                         [computed]
- Employer offers: none                                                   [stated]
- Child: CHIP (PeachCare) limit? check                                    [OPEN]
- Must-keep: Dr. A. Patel (endocrinology, Emory)                          [OPEN - verify]
- Drugs: Ozempic 1mg/wk (for T2D)                                         [OPEN - formulary]
```

Each `[OPEN]` item is either a question to ask or a verification to run. Don't
recommend until every OPEN item that could flip the recommendation is closed, or say
explicitly that it's an assumption.
