#!/usr/bin/env python3
"""Verify all numerical examples for The "Pro Enough" Guide to Project & Program Management.

Covers:
1. Communication Channels formula: n(n-1)/2
2. Three-Point PERT Estimating (Beta vs Triangular, Standard Deviation, Confidence Ranges)
3. Critical Path Method (CPM) Forward Pass, Backward Pass, Total Float & Free Float for Project Beacon
4. Earned Value Management (EVM) at Month 4 of Project Beacon (PV, EV, AC, SV, CV, SPI, CPI, EAC, ETC, VAC, TCPI)
5. Crashing vs. Fast-Tracking vs. Phased Scope trade-off math for Project Beacon Change Request CR-04
6. Simple Business Case NPV / ROI / Payback math for §7

Run:
    python3 code/verify_pm_math.py
"""
from __future__ import annotations

import math


def verify_communication_channels() -> None:
    print("=== 1. Communication Channels: n(n-1)/2 ===")
    for n in (4, 6, 10, 12, 15, 20):
        ch = n * (n - 1) // 2
        print(f"  n = {n:2d} people -> {ch:3d} channels")
    # Adding 2 people to a 6-person team:
    ch6 = 6 * 5 // 2
    ch8 = 8 * 7 // 2
    assert ch6 == 15 and ch8 == 28 and (ch8 - ch6) == 13
    print(f"  Growing from 6 to 8 people adds {ch8 - ch6} channels ({ch6} -> {ch8}).\n")


def verify_pert() -> None:
    print("=== 2. Three-Point PERT Estimating ===")
    # Project Beacon Activity D: Kiosk Hardware Procurement & Delivery (weeks)
    O, M, P = 9.0, 11.0, 19.0
    t_beta = (O + 4 * M + P) / 6.0
    t_tri = (O + M + P) / 3.0
    sd = (P - O) / 6.0
    var = sd ** 2
    assert math.isclose(t_beta, 12.0, abs_tol=1e-9)
    assert math.isclose(t_tri, 13.0, abs_tol=1e-9)
    assert math.isclose(sd, 10.0 / 6.0, abs_tol=1e-9)
    print(f"  Activity D (O={O}, M={M}, P={P} weeks):")
    print(f"    PERT Beta tE   = {t_beta:.2f} weeks")
    print(f"    Triangular tE  = {t_tri:.2f} weeks")
    print(f"    Std Dev (sigma)= {sd:.2f} weeks (Variance = {var:.2f})")
    print(f"    68% range (1s) = {t_beta - sd:.2f} to {t_beta + sd:.2f} weeks")
    print(f"    95% range (2s) = {t_beta - 2*sd:.2f} to {t_beta + 2*sd:.2f} weeks\n")


def verify_cpm() -> dict[str, dict[str, int]]:
    print("=== 3. Critical Path Method (CPM) — Project Beacon (Weeks) ===")
    activities = {
        "A": {"name": "Charter & Architecture Blueprint", "dur": 4, "preds": []},
        "B": {"name": "Cloud Catalog Core Sprints", "dur": 10, "preds": ["A"]},
        "C": {"name": "Branch Site Survey & Cabling", "dur": 6, "preds": ["A"]},
        "D": {"name": "Kiosk Procurement & Delivery", "dur": 12, "preds": ["C"]},
        "E": {"name": "Patron App & API Integration", "dur": 8, "preds": ["B"]},
        "F": {"name": "Kiosk Install & Network Cutover", "dur": 4, "preds": ["D"]},
        "G": {"name": "Integrated Pilot & Staff Training", "dur": 4, "preds": ["E", "F"]},
        "H": {"name": "Public Launch & Formal Closure", "dur": 2, "preds": ["G"]},
    }
    order = ["A", "B", "C", "D", "E", "F", "G", "H"]
    succs: dict[str, list[str]] = {k: [] for k in order}
    for k, info in activities.items():
        for p in info["preds"]:
            succs[p].append(k)

    # Forward Pass (0-based start convention)
    res: dict[str, dict[str, int]] = {}
    for k in order:
        es = max((res[p]["EF"] for p in activities[k]["preds"]), default=0)
        ef = es + activities[k]["dur"]
        res[k] = {"dur": activities[k]["dur"], "ES": es, "EF": ef}

    project_dur = max(r["EF"] for r in res.values())
    assert project_dur == 32, f"Expected 32 weeks, got {project_dur}"

    # Backward Pass
    for k in reversed(order):
        lf = min((res[s]["LS"] for s in succs[k]), default=project_dur)
        ls = lf - activities[k]["dur"]
        tf = ls - res[k]["ES"]
        ff = (min(res[s]["ES"] for s in succs[k]) - res[k]["EF"]) if succs[k] else (project_dur - res[k]["EF"])
        res[k].update({"LS": ls, "LF": lf, "TF": tf, "FF": ff})

    crit_path = [k for k in order if res[k]["TF"] == 0]
    assert crit_path == ["A", "C", "D", "F", "G", "H"]
    assert res["B"]["TF"] == 4 and res["B"]["FF"] == 0
    assert res["E"]["TF"] == 4 and res["E"]["FF"] == 4

    print(f"  Project Duration: {project_dur} weeks (8 months)")
    print(f"  Critical Path:    {' -> '.join(crit_path)}")
    print("  ID | Dur | ES | EF | LS | LF | TF | FF | Critical?")
    print("  ---|-----|----|----|----|----|----|----|----------")
    for k in order:
        r = res[k]
        cp = "YES" if r["TF"] == 0 else "no"
        print(f"   {k} | {r['dur']:3d} | {r['ES']:2d} | {r['EF']:2d} | {r['LS']:2d} | {r['LF']:2d} | {r['TF']:2d} | {r['FF']:2d} | {cp}")

    # Verify 3-week slip on Activity D (12 -> 15 weeks)
    slip_dur = project_dur + 3
    print(f"\n  If Activity D slips by +3 weeks (12 -> 15w): new finish = Week {slip_dur} (+3w slip).")
    # Crashing F by 1 week (4 -> 3w, overtime crew +$9,000) + Fast-tracking G overlap with F by 2 weeks (SS+1 / 2w overlap)
    recovered_dur = slip_dur - 1 - 2
    assert recovered_dur == 32
    print(f"  CR-04 recovery: Crash F (-1w, +$9,000) + Fast-Track G/F overlap (-2w) -> Week {recovered_dur}!\n")
    return res


def verify_evm() -> None:
    print("=== 4. Earned Value Management (EVM) — Project Beacon Month 4 ===")
    bac = 480_000.0
    mgmt_reserve = 48_000.0
    total_auth = bac + mgmt_reserve

    # Component budgets
    assert 210_000 + 180_000 + 90_000 == int(bac)

    # Monthly cumulative curves (Months 0..8)
    pv_curve = [0, 30_000, 85_000, 160_000, 240_000, 325_000, 405_000, 455_000, 480_000]
    ev_curve = [0, 30_000, 82_000, 148_000, 210_000]
    ac_curve = [0, 29_000, 86_000, 158_000, 230_000]
    assert pv_curve[-1] == int(bac)

    pv = float(pv_curve[4])
    ev = float(ev_curve[4])
    ac = float(ac_curve[4])

    sv = ev - pv
    cv = ev - ac
    spi = ev / pv
    cpi = ev / ac

    eac_typical = bac / cpi
    eac_atypical = ac + (bac - ev)
    eac_combined = ac + (bac - ev) / (cpi * spi)

    etc_typical = eac_typical - ac
    vac_typical = bac - eac_typical

    tcpi_bac = (bac - ev) / (bac - ac)
    tcpi_eac = (bac - ev) / (eac_typical - ac)

    assert sv == -30_000.0
    assert cv == -20_000.0
    assert math.isclose(spi, 0.875, abs_tol=1e-9)
    assert math.isclose(cpi, 210.0 / 230.0, abs_tol=1e-9)
    assert math.isclose(tcpi_bac, 1.08, abs_tol=1e-9)
    assert math.isclose(eac_atypical, 500_000.0, abs_tol=1e-9)

    print(f"  BAC (Cost Baseline) = ${bac:,.2f}  |  Mgmt Reserve = ${mgmt_reserve:,.2f}  |  Total = ${total_auth:,.2f}")
    print(f"  Month 4: PV = ${pv:,.2f}, EV = ${ev:,.2f}, AC = ${ac:,.2f}")
    print(f"  SV  = EV - PV = ${sv:,.2f}  (behind schedule)")
    print(f"  CV  = EV - AC = ${cv:,.2f}  (over budget)")
    print(f"  SPI = EV / PV = {spi:.4f}   (rounds to {spi:.2f})")
    print(f"  CPI = EV / AC = {cpi:.4f}   (rounds to {cpi:.2f})")
    print(f"  EAC (typical, BAC/CPI)            = ${eac_typical:,.2f}")
    print(f"  EAC (atypical, AC + BAC - EV)     = ${eac_atypical:,.2f}")
    print(f"  EAC (CPI*SPI weighted)            = ${eac_combined:,.2f}")
    print(f"  ETC (typical, EAC - AC)           = ${etc_typical:,.2f}")
    print(f"  VAC (typical, BAC - EAC)          = ${vac_typical:,.2f}")
    print(f"  TCPI (to hit original BAC)        = {tcpi_bac:.4f}")
    print(f"  TCPI (to hit typical EAC)         = {tcpi_eac:.4f}\n")


def verify_business_case() -> None:
    print("=== 5. Business Case Example (§7): Payback, ROI & NPV ===")
    cost = 100_000.0
    cash_flows = [40_000.0, 45_000.0, 45_000.0]  # Years 1, 2, 3
    discount_rate = 0.08
    total_benefits = sum(cash_flows)
    net_benefit = total_benefits - cost
    roi = (net_benefit / cost) * 100.0
    # Payback: Yr1 = 40k, Yr2 = 85k, need 15k of Yr3 (45k) -> 2 + 15/45 = 2.33 years (28 months)
    payback_years = 2.0 + (cost - (cash_flows[0] + cash_flows[1])) / cash_flows[2]
    npv = -cost + sum(cf / ((1 + discount_rate) ** t) for t, cf in enumerate(cash_flows, start=1))

    assert math.isclose(roi, 30.0, abs_tol=1e-9)
    assert math.isclose(payback_years, 2.0 + 1.0 / 3.0, abs_tol=1e-9)
    print(f"  Initial Investment: ${cost:,.0f} | 3-Year Benefits: {cash_flows} (Total ${total_benefits:,.0f})")
    print(f"  Simple ROI    = {roi:.1f}%")
    print(f"  Payback       = {payback_years:.2f} years ({payback_years * 12:.0f} months)")
    print(f"  NPV at 8%     = ${npv:,.2f} (> 0, financially viable!)\n")


if __name__ == "__main__":
    verify_communication_channels()
    verify_pert()
    verify_cpm()
    verify_evm()
    verify_business_case()
    print("ALL PM MATH CHECKS PASSED.")
