#!/usr/bin/env python3
"""
aca_math.py - deterministic math for the health-insurance-navigator skill.

Use this instead of doing subsidy or cost arithmetic in your head. Every figure
below is a PLAN YEAR 2027 parameter (verified Dec 2026). Re-verify each open
enrollment season; see references/13-reference-numbers.md.

Subcommands
-----------
  fpl        Household income as % of the federal poverty line
  ptc        Premium tax credit (APTC) estimate from MAGI + benchmark premium
  cliff      How far a household is from the 400% FPL cliff and what it is worth
  ichra      ICHRA / CHOICE arrangement affordability test (blocks or allows PTC)
  employer   Employer-coverage affordability test (employee and family members)
  oop        Out-of-pocket simulation of one plan against one usage scenario
  compare    Compare plans (JSON file) across usage scenarios (JSON file)

Examples
--------
  python3 aca_math.py fpl --magi 52000 --size 2
  python3 aca_math.py ptc --magi 52000 --size 2 --benchmark-monthly 1310
  python3 aca_math.py cliff --magi 66000 --size 1 --benchmark-monthly 1150
  python3 aca_math.py ichra --magi 48000 --size 1 --lcs-monthly 520 --allowance-monthly 300
  python3 aca_math.py employer --magi 60000 --self-monthly 180 --family-monthly 720
  python3 aca_math.py compare --plans plans.json --scenarios scenarios.json --aptc-monthly 640

All outputs are estimates. Exchanges compute the official APTC; the IRS settles
it on Form 8962. From tax year 2026 there is NO cap on repaying excess APTC.
"""
import argparse
import json
import sys

# ---------------------------------------------------------------- parameters
# 2026 HHS poverty guidelines -> used for PLAN YEAR 2027 subsidies.
FPL_2026 = {
    "contiguous": (15960, 5680),   # (1 person, each additional person)
    "AK": (19950, 7100),
    "HI": (18360, 6530),
}
# Verified against the Jan 15 2026 Federal Register notice (8-person: 55,720 / AK 69,650 / HI 64,070).

# Rev. Proc. 2026-26: applicable percentage table for taxable years beginning 2027.
APPLICABLE_PCT_2027 = [
    # (lower FPL %, upper FPL %, initial pct, final pct)
    (0, 133, 2.15, 2.15),
    (133, 150, 3.23, 4.30),
    (150, 200, 4.30, 6.78),
    (200, 250, 6.78, 8.66),
    (250, 300, 8.66, 10.22),
    (300, 400.0000001, 10.22, 10.22),
]
REQUIRED_CONTRIBUTION_PCT_2027 = 10.22   # employer & ICHRA affordability
HHS_EXEMPTION_PCT_2027 = 8.50           # hardship/affordability exemption (catastrophic access 30+)
MOOP_2027 = (12000, 24000)              # ACA max out-of-pocket (self, family)
CSR_MOOP_2027 = {"94": 4000, "87": 4000, "73": 9600}  # self-only caps; family = 2x
HSA_2027 = {"self": 4500, "family": 9000, "catch_up_55": 1000}


def fpl_base(size, state="contiguous"):
    key = state.upper() if state and state.upper() in ("AK", "HI") else "contiguous"
    first, add = FPL_2026[key]
    return first + add * (max(1, size) - 1)


def fpl_pct(magi, size, state="contiguous"):
    return 100.0 * magi / fpl_base(size, state)


def applicable_pct(pct_fpl):
    """Return the 2027 expected-contribution percentage, or None if no PTC."""
    if pct_fpl > 400:
        return None          # the cliff: no premium tax credit at all
    if pct_fpl < 100:
        return None          # generally no PTC (exception: lawfully present
                             # immigrants ineligible for Medicaid - but OBBBA
                             # removed PTC for that group from 2026)
    for lo, hi, a, b in APPLICABLE_PCT_2027:
        if lo <= pct_fpl < hi:
            if a == b:
                return a
            return a + (b - a) * (pct_fpl - lo) / (hi - lo)
    return 10.22


def csr_tier(pct_fpl):
    if 100 <= pct_fpl <= 150:
        return "94"
    if 150 < pct_fpl <= 200:
        return "87"
    if 200 < pct_fpl <= 250:
        return "73"
    return None


def ptc(magi, size, benchmark_monthly, state="contiguous"):
    p = fpl_pct(magi, size, state)
    ap = applicable_pct(p)
    out = {
        "magi": magi,
        "household_size": size,
        "fpl_base": fpl_base(size, state),
        "fpl_pct": round(p, 1),
        "csr_tier_if_silver": csr_tier(p),
        "benchmark_monthly": benchmark_monthly,
    }
    if ap is None:
        out.update({"applicable_pct": None, "expected_contribution_monthly": None,
                    "aptc_monthly": 0.0,
                    "note": "No PTC (above 400% FPL cliff or below 100% FPL). "
                            "Below 100%: check Medicaid; in non-expansion states this is the coverage gap."})
        return out
    expected = magi * ap / 100.0 / 12.0
    aptc = max(0.0, benchmark_monthly - expected)
    out.update({
        "applicable_pct": round(ap, 3),
        "expected_contribution_monthly": round(expected, 2),
        "aptc_monthly": round(aptc, 2),
        "aptc_annual": round(aptc * 12, 2),
        "note": "APTC is a fixed dollar amount; it applies to any metal level except catastrophic. "
                "Net premium = plan premium - APTC (floor $0; tobacco surcharge is never subsidized).",
    })
    return out


def cliff(magi, size, benchmark_monthly, state="contiguous"):
    limit = 4.0 * fpl_base(size, state)
    p = fpl_pct(magi, size, state)
    res = {"magi": magi, "fpl_pct": round(p, 1), "cliff_magi": round(limit, 2)}
    if magi <= limit:
        sub = ptc(magi, size, benchmark_monthly, state)
        res.update({"status": "under cliff", "headroom": round(limit - magi, 2),
                    "ptc_annual_at_risk": sub.get("aptc_annual", 0.0),
                    "advice": "Every $1 of MAGI above the headroom wipes out the full PTC. "
                              "Keep a buffer; uncapped repayment applies from tax year 2026."})
    else:
        under = ptc(limit - 1, size, benchmark_monthly, state)
        res.update({"status": "over cliff", "magi_reduction_needed": round(magi - limit + 1, 2),
                    "ptc_annual_if_under": under.get("aptc_annual", 0.0),
                    "advice": "Levers: HSA (needs HSA-eligible plan; all bronze/catastrophic qualify since 2026), "
                              "traditional IRA, pre-tax 401(k)/403(b)/457, SEP/solo-401(k) for self-employed, "
                              "timing capital gains/Roth conversions, S-corp salary. Compare lever cost vs PTC gained."})
    return res


def ichra(magi, size, lcs_monthly_self_only, allowance_monthly, state="contiguous"):
    """ICHRA/CHOICE affordability: (LCS self-only premium for the employee in their
    area - monthly allowance) must be <= 10.22% of household income / 12."""
    employee_cost = max(0.0, lcs_monthly_self_only - allowance_monthly)
    threshold = magi * REQUIRED_CONTRIBUTION_PCT_2027 / 100.0 / 12.0
    affordable = employee_cost <= threshold
    return {
        "employee_net_lcs_monthly": round(employee_cost, 2),
        "affordability_threshold_monthly": round(threshold, 2),
        "affordable": affordable,
        "meaning": ("AFFORDABLE: whether you accept or decline, you (and family covered by the offer) "
                    "cannot get PTC. Take the ICHRA." if affordable else
                    "UNAFFORDABLE: you may DECLINE (opt out) the ICHRA and claim PTC instead, if otherwise "
                    "eligible. Accepting it always forfeits PTC. Compare ICHRA allowance vs your PTC."),
        "note": "Uses the lowest-cost SILVER self-only premium where the employee lives (or works, if the "
                "employer uses the work-site safe harbor), at the age the employer uses. "
                "Employers may use the Jan 1 age / prior-year LCS safe harbors; the exchange will apply its own data.",
    }


def employer(magi, self_monthly, family_monthly=None):
    thr = magi * REQUIRED_CONTRIBUTION_PCT_2027 / 100.0 / 12.0
    res = {"threshold_monthly": round(thr, 2),
           "employee_affordable": self_monthly <= thr}
    if family_monthly is not None:
        res["family_members_affordable"] = family_monthly <= thr
        res["meaning"] = ("Employee: " + ("blocked from PTC" if res["employee_affordable"] else "may get PTC") +
                          "; spouse/dependents: " + ("blocked from PTC" if res["family_members_affordable"]
                                                     else "may get PTC (family-glitch fix)") +
                          ". Also requires the plan to provide minimum value (60% AV, hospital+physician).")
    return res


# ------------------------------------------------------------ OOP simulation
def simulate_oop(plan, services, tier="self"):
    """
    plan: {
      "name": str, "premium_monthly": float, "deductible": float, "moop": float,
      "coinsurance": 0.2,                 # default coinsurance after deductible
      "hsa_eligible": bool,
      "rules": {                          # optional per-service overrides
         "pcp":   {"copay": 40, "ded_applies": false},
         "er":    {"coinsurance": 0.4, "ded_applies": true},
         "generic": {"copay": 20, "ded_applies": false},
         ... any service key used in scenarios ...
      },
      "preventive_free": true
    }
    services: list of {"service": "pcp", "allowed": 180, "count": 3}
    Single-person model (use per-person embedded deductible logic for families
    by running each member and capping the sum at the family MOOP).
    """
    ded_left = plan["deductible"]
    moop_left = plan["moop"]
    total = 0.0
    lines = []
    for s in services:
        svc = s["service"]
        rule = plan.get("rules", {}).get(svc, {})
        for _ in range(int(s.get("count", 1))):
            allowed = float(s["allowed"])
            if svc == "preventive" and plan.get("preventive_free", True):
                pay = 0.0
            elif "copay" in rule and not rule.get("ded_applies", False):
                pay = min(rule["copay"], allowed)
            else:
                pay = 0.0
                remaining = allowed
                if rule.get("ded_applies", True) and ded_left > 0:
                    d = min(ded_left, remaining)
                    pay += d
                    ded_left -= d
                    remaining -= d
                if remaining > 0:
                    if "copay" in rule:
                        pay += min(rule["copay"], remaining)
                    else:
                        pay += remaining * rule.get("coinsurance", plan.get("coinsurance", 0.2))
            pay = min(pay, moop_left)
            moop_left -= pay
            total += pay
        lines.append((svc, s.get("count", 1), s["allowed"]))
    return round(total, 2)


def compare(plans, scenarios, aptc_monthly=0.0, hsa_tax_rate=0.0, hsa_contrib=0.0):
    """Annual total cost = 12*(premium - APTC, floored at 0) + simulated OOP
    - HSA tax savings (only for HSA-eligible plans, if a contribution is planned)."""
    rows = []
    for p in plans:
        net_prem = max(0.0, p["premium_monthly"] - aptc_monthly) * 12
        hsa_save = hsa_contrib * hsa_tax_rate if p.get("hsa_eligible") else 0.0
        row = {"plan": p["name"], "net_premium_annual": round(net_prem, 2),
               "hsa_tax_savings": round(hsa_save, 2), "worst_case": round(net_prem + p["moop"] - hsa_save, 2)}
        for sc in scenarios:
            oop = simulate_oop(p, sc["services"])
            row[sc["name"]] = round(net_prem + oop - hsa_save, 2)
        rows.append(row)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("fpl"); a.add_argument("--magi", type=float, required=True)
    a.add_argument("--size", type=int, required=True); a.add_argument("--state", default="contiguous")

    b = sub.add_parser("ptc"); b.add_argument("--magi", type=float, required=True)
    b.add_argument("--size", type=int, required=True); b.add_argument("--benchmark-monthly", type=float, required=True)
    b.add_argument("--state", default="contiguous")

    c = sub.add_parser("cliff"); c.add_argument("--magi", type=float, required=True)
    c.add_argument("--size", type=int, required=True); c.add_argument("--benchmark-monthly", type=float, required=True)
    c.add_argument("--state", default="contiguous")

    d = sub.add_parser("ichra"); d.add_argument("--magi", type=float, required=True)
    d.add_argument("--size", type=int, default=1); d.add_argument("--lcs-monthly", type=float, required=True)
    d.add_argument("--allowance-monthly", type=float, required=True)

    e = sub.add_parser("employer"); e.add_argument("--magi", type=float, required=True)
    e.add_argument("--self-monthly", type=float, required=True); e.add_argument("--family-monthly", type=float)

    f = sub.add_parser("compare"); f.add_argument("--plans", required=True); f.add_argument("--scenarios", required=True)
    f.add_argument("--aptc-monthly", type=float, default=0.0)
    f.add_argument("--hsa-tax-rate", type=float, default=0.0, help="marginal fed+state+FICA rate if via payroll, e.g. 0.30")
    f.add_argument("--hsa-contrib", type=float, default=0.0)

    args = ap.parse_args(argv)
    if args.cmd == "fpl":
        out = {"fpl_base": fpl_base(args.size, args.state), "fpl_pct": round(fpl_pct(args.magi, args.size, args.state), 1),
               "csr_tier_if_silver": csr_tier(fpl_pct(args.magi, args.size, args.state))}
    elif args.cmd == "ptc":
        out = ptc(args.magi, args.size, args.benchmark_monthly, args.state)
    elif args.cmd == "cliff":
        out = cliff(args.magi, args.size, args.benchmark_monthly, args.state)
    elif args.cmd == "ichra":
        out = ichra(args.magi, args.size, args.lcs_monthly, args.allowance_monthly)
    elif args.cmd == "employer":
        out = employer(args.magi, args.self_monthly, args.family_monthly)
    elif args.cmd == "compare":
        with open(args.plans) as fh:
            plans = json.load(fh)
        with open(args.scenarios) as fh:
            scenarios = json.load(fh)
        out = compare(plans, scenarios, args.aptc_monthly, args.hsa_tax_rate, args.hsa_contrib)
    json.dump(out, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
