# 07 — Networks, Drugs and Access: Verifying the Hard Constraints

A plan is only as good as the doctors who'll actually see you and the drugs it actually
pays for. Directories and formularies are **claims, not facts**. This module is the
verification protocol for finalists.

---

## 1. Why verification is mandatory

- Provider directories are wrong **25–50% of the time** (CMS audits found roughly half of
  listed locations had errors; mental health directories are worst; "ghost networks" list
  clinicians who don't take the plan, aren't accepting patients, or left years ago).
- One physician can have ~50 different phone numbers across sources; NPPES and other
  databases conflict.
- "Accepts Blue Cross" means nothing. Carriers run **several networks** (e.g., a broad
  employer PPO network and a narrow exchange EPO network) under the same brand. Offices
  often confuse them.
- Formularies change mid-year (drugs can be removed or moved to a higher tier with notice)
  and PA criteria aren't in the formulary list.

## 2. Provider verification protocol (each must-keep provider × each finalist)

1. **Identify exactly**: full name, NPI (NPPES registry), specialty, *which location*
   (networks are location-specific), and the hospital(s) where they admit/deliver/operate.
2. **Check the carrier's directory for that plan year and that network name** (not
   "all plans"). Use the Marketplace API `/providers/covered` (HealthCare.gov states) or
   the plan's directory link from the SBC.
3. **Call the provider's billing office** (not the front desk if possible):
   "Are you in network for **[Carrier] [network name, e.g., 'Ambetter Select' / 'Blue
   Essentials']**, plan **[exact plan name and HIOS ID]**, for **[year]**, at **[this
   location]**? Is Dr. X accepting new patients on that plan?"
4. **Call the carrier** with the NPI and location; ask the same; **get a reference number,
   the rep's name and date.** Under the No Surprises Act, if a patient relies on an
   incorrect directory and sees an out-of-network provider, cost-sharing is limited to
   in-network levels; the reference number is your evidence.
5. **Check the facility, not just the doctor**: an in-network surgeon at an out-of-network
   hospital (or vice versa) creates bills. Check anesthesiology, radiology, pathology,
   labs, and neonatology groups for planned hospital care (NSA protects ancillaries at
   in-network facilities for most services, but verify for elective care).
6. **Check referrals and PA**: HMO/EPO plans may require a PCP referral for specialists;
   some require PA for imaging, PT, surgery. Ask what's needed for this person's known care.
7. **Record**: provider, plan, network, status, source, date, reference #.

Red flags: provider says "we take most plans"; directory lists a specialist at 10
locations; mental health provider listed but "waitlist only"; a plan whose network has
no in-network hospital with an L&D unit, NICU level needed, or cancer center nearby.

## 3. Network adequacy in practice

- Check **hospital** coverage first (where you'd go in an emergency, where you'd deliver,
  where you'd get surgery), then specialists, then PCP.
- **Cancer and complex care**: check NCI-designated cancer centers and academic medical
  centers. Narrow exchange networks often exclude them; some plans include them only
  for second opinions or via a tiered/out-of-area benefit.
- **Children's hospitals**: often out of narrow networks. Important for kids with complex
  conditions.
- **Out-of-area needs**: college students, snowbirds, split households, frequent travelers.
  HMO/EPO = emergencies only out of area. Look for PPO, national network flag in Plan
  Attributes PUF, or a BlueCard-type arrangement. Student health plans and Medicaid in the
  school state are alternatives.
- **Tiered networks**: lower cost-sharing at "tier 1" providers. Model the tier the
  person's providers are in.
- **Mental health**: verify each therapist; consider telehealth providers in network;
  out-of-network benefits (PPO) with superbills may be the real path. Parity law (MHPAEA)
  requires comparable treatment limits.

## 4. Drug verification protocol (each must-have drug × each finalist)

1. **Identify exactly**: drug name, strength, dose form, quantity per month, brand vs generic
   requirement. Get the **RxCUI** (NLM RxNav or `/drugs/autocomplete`).
2. **Check coverage per plan**: `/drugs/covered` (HealthCare.gov states), the issuer's
   `drugs.json`, or the formulary PDF. Record: tier, PA, step therapy (ST), quantity limit (QL),
   specialty pharmacy requirement, mail-order requirement.
3. **Translate tier to cost**: copay vs coinsurance; does the drug deductible apply? A
   "Tier 4 specialty: 40% after deductible" on a $6,000/month drug means the person hits
   MOOP in the first month or two.
4. **PA/ST reality check**: read the carrier's PA criteria (published separately). Ask the
   prescriber's office: "Has [Carrier] approved this drug for your patients on exchange
   plans?" Offices know which carriers fight.
5. **If not covered**: ACA plans must offer a **formulary exception** process (standard
   decision within 72 hours, expedited within 24 hours; external review if denied).
   Factor in hassle risk; it's not the same as covered.
6. **Transition fills**: when switching plans, ask about a transition supply while an
   exception/PA is processed.
7. Same carrier, different formulary: check the formulary ID (Plan Attributes PUF) per plan.

## 5. Copay accumulators and maximizers (huge for specialty drugs)

- **Accumulator**: manufacturer copay-card payments do **not** count toward the deductible
  or MOOP. The card runs out mid-year, then the patient faces the full deductible again.
- **Maximizer**: the plan sets cost-sharing to drain the card's annual max evenly, often
  by designating the drug "non-essential health benefit" (so it doesn't count to MOOP).
  Patient may pay ~$0, but the program can end abruptly; switching plans matters.
- ~40% of marketplace plans used one in 2026. About 26 states + DC + PR **ban or restrict**
  accumulators for state-regulated plans (including marketplace plans); self-funded
  employer plans are exempt (ERISA).
- How to find out: search the plan's documents for "copay assistance", "accumulator",
  "variable copay", "SaveOnSP", "PrudentRx", or call: "Do manufacturer copay assistance
  payments count toward my deductible and out-of-pocket maximum on this plan?"
- Model both cases: with the card counting, and without.

## 6. Cheaper paths around the plan (sometimes better than coverage)

| Path | When it beats insurance pricing | Caveats |
|---|---|---|
| Cash discount cards (GoodRx, SingleCare) | Generics during the deductible; drugs not on formulary | Usually doesn't count toward deductible/MOOP. Ask the plan if it accepts receipts (rare) |
| Mark Cuban Cost Plus Drugs / pharmacy cash prices | Many generics for a few dollars + markup | Same |
| Manufacturer DTC programs (LillyDirect, NovoCare, Pfizer etc.) | Cash GLP-1s and select brands at fixed monthly prices | Not insurance; check whether plan covers first |
| Patient assistance programs (manufacturer foundations) | Low income, uninsured/underinsured | Income limits; Medicare rules differ |
| Direct primary care (DPC) | Frequent primary care, chronic management | From 2026, ≤$150/$300 per month DPC fees are HSA-compatible |
| Cash-price surgery centers / imaging (cash price lists) | Imaging/procedures while deductible unmet | Doesn't count toward deductible unless plan allows; compare to the plan's allowed amount |
| Hospital financial assistance (charity care) | Low/moderate income; big hospital bills | Nonprofit hospitals must have written policies; apply even after billing |
| Telehealth plan benefit | Minor acute care | Often $0 pre-deductible on HSA plans (safe harbor is permanent) |

## 7. Dental, vision and other adjacent coverage

- Pediatric dental is an EHB; it may be embedded or sold separately (stand-alone dental
  plans, SADPs). Adult dental/vision is optional and usually sold separately.
- Adult dental plans: annual maximums ($1–2K), waiting periods (6–12 months for major work),
  and frequency limits. Often a dental discount plan or cash pricing beats them; model it.

## 8. Output of this module

For each finalist, a verification ledger:
```
Plan: [name / HIOS ID / network name]
Providers: Dr. A (NPI) — IN, accepting, verified by phone 12/8 ref #123 | Hospital X — IN (directory only)
Drugs: drug B 20mg (RxCUI) — Tier 2, no PA | drug C — Tier 5 specialty, PA + ST; accumulator: YES (state allows)
Out-of-area: none needed
Open items: confirm PA criteria for drug C; call Hospital X billing
```
Anything only "directory-verified" stays flagged until a phone verification.
