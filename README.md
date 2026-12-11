# Health Insurance Navigator — agent skill pack

A knowledge base and reasoning harness that lets an agent help **any individual** buying
their own coverage (marketplace shoppers, ICHRA/CHOICE employees, people choosing in
employer open enrollment, early retirees, people between jobs) find the best plan they can
actually get, and understand why. It works from the buyer's side: no commissions and no
carrier preference.

Current to **plan year 2027** (research as of Dec 7, 2026).

## How it's organized

```
SKILL.md                      Entry point: stance, principles, Insurance State (A-H),
                              the gate-based decision tree (Gates 0-9), branch triggers,
                              output contract, module map
references/
  01 insurance-state-diagnosis    What to ask, why each question matters, inference rules
  02 coverage-pathways            Every coverage source and how they block/unlock each other
  03 subsidy-and-income-engine    MAGI, household, FPL, APTC, CSR, cliff, reconciliation
  04 plan-anatomy                 Deductibles, MOOP, metals, CSR variants, networks, plan IDs
  05 plan-universe-crawl          Enumerate every plan: API, PUFs, SBMs, off-exchange, MRFs
  06 cost-modeling                Total annual cost, scenarios, breakeven, HSA, heuristics
  07 networks-drugs-and-access    Verification protocols, accumulators, cash-pay paths
  08 traps-and-hidden-knowledge   56 traps brokers miss or won't tell you
  09 special-situations           16 playbooks (ICHRA, retiree, Medicare, pregnancy, ...)
  10 explaining-tradeoffs         Framing, decision memo template, scripts, glossary
  11 enrollment-mechanics-and-after  Windows, payment, DMIs, bills, NSA, appeals, taxes
  12 employer-plan-open-enrollment  Employee-side choice among employer options
  13 reference-numbers            Every 2027 figure with source and status
  14 worked-cases                 10 end-to-end cases with computed numbers
scripts/
  aca_math.py                     Deterministic calculator: fpl, ptc, cliff, ichra,
                                  employer, compare (scenario cost engine)
  examples/                       Plan and scenario JSON for compare
sources.md                        Bibliography (Out-of-Pocket articles, IRS/CMS/KFF)
```

## Use it from ChatGPT, Claude or another chat assistant

No install needed. Paste this into any assistant that can open web links:

> I need help choosing a US health insurance plan for 2027. Act as my health insurance navigator: first open and follow https://raw.githubusercontent.com/alanrisal/health-insurance/main/START.md (it loads the skill and says what to ask me), then ask me your first questions.

`web/start.html` is a one-page launcher that opens this prompt in ChatGPT, Claude, Perplexity or Grok (and copies it for Gemini). `?llm=chatgpt` (or `claude`, `perplexity`, `grok`) redirects straight there.

## Quick start for an agent

1. Read `SKILL.md`. Follow the gates; load a reference module only when its gate is active.
2. Use the script for every number:
   ```
   python3 scripts/aca_math.py ptc --magi 52000 --size 2 --benchmark-monthly 1310
   python3 scripts/aca_math.py cliff --magi 92000 --size 2 --benchmark-monthly 2400
   python3 scripts/aca_math.py ichra --magi 48000 --lcs-monthly 520 --allowance-monthly 300
   python3 scripts/aca_math.py employer --magi 70000 --self-monthly 150 --family-monthly 900
   python3 scripts/aca_math.py compare --plans scripts/examples/plans_2027_standardized.json \
       --scenarios scripts/examples/scenarios_example.json --aptc-monthly 600
   ```
3. Real plan data: the CMS Marketplace API needs a free API key (HealthCare.gov states
   only); state exchanges need their own shopping tools (see `references/05`).

## Maintenance

Each year (Aug–Oct) update `references/13-reference-numbers.md` and the constants at the
top of `scripts/aca_math.py`: applicable % table, required contribution %, FPL, MOOP,
CSR MOOPs, HSA/FSA/QSEHRA limits, standardized plan designs, OE dates, and the status of
litigation and legislation. Watch for Congress restoring enhanced subsidies in 2027.

This pack is decision support, not legal, tax or medical advice. Always verify
plan-specific facts with the exchange, the carrier and the provider.
