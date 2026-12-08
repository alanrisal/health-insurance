# 05 — Crawling the Plan Universe

How to find **every** plan and pathway available to this person, with real prices and
verified details, instead of the 10 plans a broker or a carrier's own site shows.

Principle: **enumerate wide, filter on hard constraints, verify narrow.** Enumeration is
cheap (APIs and public files). Verification is expensive (calls, portals), so spend it only
on finalists.

---

## 1. The layers of the plan universe

| Layer | What's in it | Where to find it |
|---|---|---|
| L1 On-exchange QHPs | Every carrier, metal, network type and CSR variant sold on the exchange for the county | HealthCare.gov states: Marketplace API + CMS PUFs. State exchanges: the state's own shopping tool (anonymous "browse plans" mode) and published plan lists/rate filings |
| L2 Off-exchange ACA plans | Same carriers' off-exchange versions, off-exchange-only plans (unloaded silver, special HSA designs), carriers that sell only off-exchange | Carrier websites (quote tools), state rate filings (SERFF), state insurance department plan lists, brokers' quoting engines |
| L3 Employer-linked | Own/spouse/parent employer plans, ICHRA, QSEHRA, COBRA, retiree coverage, student plans | Benefits guide, SBCs, COBRA notice, allowance letter |
| L4 Public | Medicaid, CHIP, BHP, Medicare, TRICARE/VA, IHS | State Medicaid site; Marketplace API `/states/{st}/medicaid`; Medicare Plan Finder |
| L5 Non-ACA (labeled) | STLDI, Farm Bureau, HCSM, indemnity, DPC, discount plans | Only if legal in the state and requested or needed; always shown next to the ACA alternative |

Never stop at L1 for unsubsidized people, ICHRA participants, or anyone in a state with
silver loading or off-exchange-only designs.

---

## 2. HealthCare.gov states: the Marketplace API

Base: `https://marketplace.api.healthcare.gov/api/v1` · auth: `?apikey=KEY` (request a free
key from CMS's developer portal). Covers HealthCare.gov (FFE) and SBE-FP states, **not**
full state-based exchanges. Default year = the current OE year; pass `year` explicitly.

### Core calls
```
GET  /counties/by/zip/{zip}                      -> county FIPS list (ZIPs can span counties)
GET  /rate-areas?state=&zipcode=&fips=           -> rating area
POST /households/eligibility/estimates           -> APTC, CSR level, Medicaid/CHIP flags per person
POST /households/slcsp | /lcsp | /lcbp           -> benchmark, lowest silver, lowest bronze premiums
POST /households/ichra                           -> lowest-cost silver + ICHRA affordability
GET  /households/pcfpl?year=&state=&size=&income= -> % of FPL
POST /plans/search                                -> plan list with household-specific premiums (paged)
POST /plans/search/stats                          -> counts by metal/type/issuer (sanity checks)
GET|POST /plans/{plan_id}                         -> full plan detail (benefits, cost sharing, links)
GET  /plans/{plan_id}/quality-ratings             -> QRS star ratings
GET  /crosswalk?year=&plan_id=&state=&zipcode=&fips= -> what last year's plan became
GET  /issuers, /issuers/{id}                      -> carriers
GET  /drugs/autocomplete?q= | /drugs/search?q=    -> RxCUI lookup
GET  /drugs/covered?year=&drugs=RXCUI,..&planids=ID,.. -> coverage per plan
GET  /providers/autocomplete | /providers/search?q=&zipcode=&type= -> NPI lookup
GET  /providers/covered?year=&providerids=NPI,..&planids=ID,.. -> network status per plan
GET  /coverage/search, /coverage/stats            -> provider/drug coverage search helpers
GET  /states/{st}/medicaid, /states/{st}/poverty-guidelines
```

### Household object (plans/search, eligibility)
```json
{
  "market": "Individual",
  "year": 2027,
  "place": {"countyfips": "48453", "state": "TX", "zipcode": "78701"},
  "household": {
    "income": 62000,
    "has_married_couple": true,
    "effective_date": "2027-01-01",
    "people": [
      {"age": 45, "aptc_eligible": true, "gender": "Female", "uses_tobacco": false,
       "is_pregnant": false, "is_parent": true, "has_mec": false, "relationship": "Self",
       "utilization": "Medium"},
      {"age": 47, "aptc_eligible": true, "gender": "Male", "uses_tobacco": false,
       "relationship": "Spouse", "utilization": "Low"},
      {"age": 12, "aptc_eligible": true, "relationship": "Child", "has_mec": true}
    ]
  },
  "filter": {"metal_levels": [], "types": [], "hsa": null, "drugs": ["RXCUI"],
             "providers": ["NPI"], "division": "HealthCare"},
  "aptc_override": null, "csr_override": null, "catastrophic_override": null,
  "offset": 0, "sort": "premium", "order": "asc"
}
```
- `has_mec: true` for a member on CHIP/Medicaid/employer coverage removes them from the
  premium calculation.
- `aptc_eligible: false` for members blocked from PTC (affordable employer offer,
  non-qualifying immigration status from 2027).
- `uses_tobacco` + `last_tobacco_use_date` affect surcharge.
- `utilization` (Low/Medium/High) drives the API's `oopc` (estimated out-of-pocket) field.
  Treat it as a rough cross-check; build your own scenarios (`06`).
- Results are paged (10 per page in practice): loop `offset` until `total` is reached.
- Give `dob` instead of `age` when you have it: the API then applies plan-specific rating
  age rules relative to `effective_date` (if both are sent, `age` wins).
- Standardized plans carry `design_type` DESIGN1–DESIGN5; `NOT_APPLICABLE` = non-standardized.
- The API keeps at least the last three plan years; it is rate limited (limits in headers).
- `catastrophic_override: true` shows catastrophic plans (for under-30s / exemption holders).
- `csr_override` lets you see CSR-variant cost sharing explicitly.

### Crawl recipe (HealthCare.gov states)
1. ZIP → county FIPS (ask the person if the ZIP spans counties).
2. `eligibility/estimates` → APTC and CSR. Cross-check with `scripts/aca_math.py ptc`.
3. `plans/search` with no filters → full list (all metals, all types). Also run with
   `catastrophic_override` if anyone could be eligible.
4. For must-have drugs: `drugs/autocomplete` → RxCUI (exact strength/form) → `drugs/covered`
   for every plan ID. Record tier, PA, step therapy, quantity limits when available.
5. For must-have providers: `providers/search` → NPI → `providers/covered` for every plan ID.
6. `plans/{id}` for finalists → full cost-sharing table, SBC URL, formulary URL, directory URL.
7. `quality-ratings` for finalists.
8. Prior plan: `crosswalk` to see what the person will be auto-renewed into.

## 3. CMS Exchange Public Use Files (bulk, for deep analysis)

Annual downloads (PY2014–PY2027) from CMS CCIIO. FFE and SBE-FP states only.

| PUF | Use it for |
|---|---|
| **Plan Attributes** | Every plan and variant: metal, type (HMO/EPO/PPO/POS), deductibles (medical, Rx, combined, family, embedded), MOOP, HSA eligibility, **Network ID**, **Formulary ID**, SBC/brochure/formulary URLs, national network flag, out-of-country coverage, wellness programs |
| **Benefits and Cost Sharing** | Plan-variant-level copay/coinsurance for every EHB category, in/out-of-network, limits, "subject to deductible" flags |
| **Rate** | Premiums by age, tobacco and rating area (validate API results; compute for any age) |
| **Service Area** | Which counties/ZIPs each issuer serves |
| **Business Rules** | Dependent rules, max age, allowed relationships |
| **Network** | Provider directory URLs by network ID |
| **Plan ID Crosswalk** | Last year → this year mapping |
| **Machine-readable URL** | Index URLs for each issuer's `providers.json`, `drugs.json`, `plans.json` |
| **Transparency in Coverage** | Issuer- and plan-level **claims received, denied (in-network/out-of-network), appeals, and denial reasons**. Rare public signal of carrier behavior |
| **Quality (QRS)** | 1–5 star ratings |
| **Enrollee Survey** | Member experience |

**How to use**: join Plan Attributes ↔ Service Area (county) ↔ Rate (age/rating area) ↔
Benefits. Group by `NetworkId` and `FormularyId` to collapse 60 "different" plans into the
handful of real network/formulary combinations. That's the key insight for comparing
options: a county with 70 plans may have only 6 networks and 4 formularies.

## 4. Issuer machine-readable files (QHP provider and formulary JSON)

Every FFE QHP issuer must publish JSON at the URL in the MR-URL PUF:
- `index.json` → URLs for `plans.json`, `providers.json`, `drugs.json`.
- `drugs.json` entries: `rxnorm_id`, `drug_name`, and per plan: `plan_id`, `drug_tier`,
  `prior_authorization`, `step_therapy`, `quantity_limit`.
- `providers.json`: `npi`, names, addresses, specialties, accepting status, and per plan:
  `plan_id`, `network_tier`.
- Files can be large; stream them. Known accuracy issues: they are only as good as the
  carrier's directory (see `07`).
- CMS interoperability rules also require MA, Medicaid/CHIP and FFE QHP issuers to run
  FHIR **Provider Directory APIs**; many carriers' directories can be queried that way.

## 5. State-based exchanges (22 full SBMs for PY2027; Oregon is new, GA and IL already run their own)

No CMS API or PUF coverage. Options:
1. The exchange's anonymous **shop/browse/window-shop** tool (most let you enter ZIP,
   ages and income without an account). Enumerate all plans; record premium after
   subsidy, deductible, MOOP, network name.
2. The exchange's published plan and rate lists, press releases (carrier lists, average
   rate changes), and the **state insurance department rate review** pages
   (ratereview.healthcare.gov also aggregates filings).
3. **SERFF filing access** (most states): rate and form filings show every plan, including
   off-exchange-only plans, with benefit designs.
4. Carrier websites and their own quote tools (often include off-exchange products).
5. State-specific programs: CA (Covered California, state subsidies, enhanced CSR),
   NY (Essential Plan), MA (ConnectorCare), NJ (NJ Health Plan Savings), MD (young adult
   subsidy, state subsidy), CO (OmniSalud, Colorado Option plans), WA (Cascade Care,
   Cascade Select public option), NM (state backfill), MN (MinnesotaCare), DC, CT (Covered CT).

## 6. Off-exchange sweep (always for >400% FPL, ICHRA, and silver-loading states)

1. List every carrier licensed in the individual market for the county (state insurance
   department; rate filings).
2. For each, pull off-exchange plans and prices (carrier quote tool or broker quoting engine).
3. Flag **off-exchange-only silver plans without CSR load**, off-exchange-only HSA designs,
   and any carrier that sells only off-exchange.
4. Same plan sold on and off exchange must cost the same; differences come from
   different plan IDs. Confirm the plan ID before claiming a saving.
5. ICHRA: an off-exchange plan lets the employee pay any balance pre-tax through the
   employer's cafeteria plan (if offered). On-exchange balance = post-tax.
6. Remember: off-exchange = **no PTC, even at tax time**. Never put a PTC-eligible person
   off-exchange without showing what they'd forfeit.

## 7. Employer-linked layer

Collect for each offer: plan names, employee cost per pay period (self, self+spouse,
self+child(ren), family), deductibles, MOOP, HSA seed, network name (carrier + network),
Rx tiers, spousal surcharge, tobacco surcharge, wellness incentives, plan year dates.
The SBC for each option is mandatory and must be provided on request.

## 8. Price and quality signals beyond the plan list

| Signal | Source | Use |
|---|---|---|
| Carrier claims denial rate | TC-PUF; KFF analyses (2024 data: in-network denial rates 3%–36% by insurer; state averages 7% SD to 27% HI) | Flag high-denial carriers, especially for heavy users |
| Appeal outcomes | KFF: <1% of denials appealed; insurers upheld 66% (so ~1/3 overturned) | Encourage appeals |
| QRS stars | Marketplace API / Quality PUF | Tie-breaker |
| Complaint ratios | NAIC Consumer Insurance Search (complaint index by company) | Tie-breaker; service red flags |
| Carrier stability | New entrants, exits (11 carriers exiting ≥1 state for 2027; Cigna leaving its 11 states), past insolvencies (e.g., co-op failures, Friday Health Plans in 2023) | Insolvency resets deductibles and disrupts care mid-year |
| Negotiated prices | Insurer **Transparency in Coverage** files (in-network rates and OON allowed amounts) and the insurer's member price-estimator tool (required for all items and services); hospital price transparency files; aggregators (e.g., Turquoise Health) | Estimate the cost of a planned procedure under each carrier; rates for the same C-section can differ by $35–40K between hospitals and 2× within one hospital by payer |
| Provider identity | NPPES NPI Registry API | Exact NPI, practice locations |
| Drug identity | NLM RxNav (RxNorm) API | RxCUI for the exact strength/form |

## 9. The crawl algorithm (end to end)

```
INPUT: insurance state (01), coverage units (02/03), must-haves, scenarios (06)

1. For each coverage unit:
   a. Determine eligible layers (L1-L5) from gates.
   b. Enumerate all plans per layer for the unit's county and ages.
2. Normalize each plan to a common schema:
   plan_id, layer, carrier, network_id/name, type, metal/variant, premium_gross,
   premium_net (after APTC/ICHRA), deductible (ind/fam, embedded?), rx_deductible, moop,
   cost-sharing map {pcp, specialist, urgent, er, inpatient, outpatient_surgery, imaging,
   lab, mental_health, generic, pref_brand, nonpref_brand, specialty} with ded_applies,
   hsa_eligible, out_of_area, oon_coverage, formulary_id, sbc_url, quality_stars,
   carrier_denial_rate.
3. Collapse by (carrier, network_id, formulary_id) to see the real choices.
4. HARD FILTERS (drop, but log why):
   - Any must-keep provider/facility not in network -> drop (or flag "would need to switch").
   - Any must-have drug not covered and no acceptable alternative -> drop/flag.
   - Out-of-area needs not met -> drop/flag.
   - Premium unaffordable by the person's stated ceiling -> flag, don't drop.
5. SCORE with 06: annual total cost by scenario, worst case, HSA value, cash-flow fit.
6. SHORTLIST 3-5; VERIFY each (07): call the provider office with the exact plan and
   network name; check formulary PDF and PA criteria; confirm the plan ID on the exchange.
7. OUTPUT: finalists + the excluded "near misses" with the reason (e.g., "cheapest plan,
   but your cardiologist isn't in its network").
```

## 10. Crawl hygiene

- **Year**: during OE you're shopping next year's plans; make sure every data source
  is the coverage year, not the current year.
- **Age**: premiums use age on the effective date (some states use age at issue/renewal).
- **Rating area by county**, not ZIP alone.
- **Plan counts**: if your enumeration count differs from the exchange's count for the
  same inputs, find out why before recommending.
- **Snapshot and cite**: record the timestamp and source for every premium you show.
- **Rate changes after OE start** are rare but do happen (and, in litigated years, plan
  designs changed late, as with the August 2026 standardized-plan restoration). Re-check
  finalists the day the person enrolls.
