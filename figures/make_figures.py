#!/usr/bin/env python3
"""Generate clean, print-ready SVG figures for The "Pro Enough" Guide to Project & Program Management.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_LIGHT = "#eff6ff"
RED = "#dc2626"
RED_LIGHT = "#fef2f2"
GREEN = "#16a34a"
GREEN_LIGHT = "#f0fdf4"
AMBER = "#d97706"
AMBER_LIGHT = "#fffbeb"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .title {{ font-size: 14px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sub {{ font-size: 11px; font-weight: 600; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11.5px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 10.5px; fill: {SLATE}; }}\n"
        f"      .xs {{ font-size: 10px; fill: {MUTED}; }}\n"
        f"    </style>\n"
        f'    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrow-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def fig01_portfolio_program_project() -> str:
    """Strategy -> Portfolio -> Program -> Projects vs. Ongoing Operations."""
    w, h = 760, 410
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">Organizational Hierarchy: Strategy, Portfolios, Programs, Projects &amp; Operations</text>')

    # Level 1: Organizational Strategy
    p.append(f'<rect x="190" y="44" width="380" height="48" rx="8" fill="{INK}"/>')
    p.append('<text x="380" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">ORGANIZATIONAL STRATEGY</text>')
    p.append('<text x="380" y="82" text-anchor="middle" font-size="10.5" fill="#cbd5e1">Long-term mission, multi-year goals &amp; value targets</text>')

    # Arrow down to Portfolio
    p.append(f'<line x1="380" y1="92" x2="380" y2="112" stroke="{SLATE}" stroke-width="2" marker-end="url(#arrow)"/>')

    # Level 2: Portfolio container
    p.append(f'<rect x="24" y="116" width="530" height="248" rx="10" fill="{BLUE_LIGHT}" stroke="{BLUE}" stroke-width="1.8"/>')
    p.append(f'<text x="40" y="138" font-size="12.5" font-weight="700" fill="{BLUE}">PORTFOLIO  ("Doing the Right Work")</text>')
    p.append(f'<text x="40" y="154" class="sm">Selects, funds &amp; prioritizes programs and standalone projects to hit strategic goals</text>')

    # Inside Portfolio: Program box (left) + Standalone Project (right)
    p.append(f'<rect x="40" y="168" width="346" height="182" rx="8" fill="#ffffff" stroke="{AMBER}" stroke-width="1.8"/>')
    p.append(f'<rect x="40" y="168" width="346" height="32" rx="8" fill="{AMBER_LIGHT}" stroke="{AMBER}" stroke-width="1"/>')
    p.append(f'<text x="54" y="189" font-size="12" font-weight="700" fill="{AMBER}">PROGRAM  ("Coordinating Shared Benefits")</text>')
    p.append(f'<text x="54" y="216" class="xs">Manages interdependent projects together for benefits none achieves alone</text>')

    # 3 component projects inside Program
    projs = [
        ("Project A", "Cloud Catalog", "Agile"),
        ("Project B", "4-Branch Wi-Fi", "Predictive"),
        ("Project C", "Staff Launch", "Hybrid"),
    ]
    for i, (t1, t2, tag) in enumerate(projs):
        bx = 52 + i * 109
        p.append(f'<rect x="{bx}" y="228" width="100" height="72" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.4"/>')
        p.append(f'<text x="{bx+50}" y="248" text-anchor="middle" class="lbl">{t1}</text>')
        p.append(f'<text x="{bx+50}" y="264" text-anchor="middle" class="xs">{t2}</text>')
        p.append(f'<rect x="{bx+18}" y="274" width="64" height="18" rx="9" fill="{BLUE_LIGHT}" stroke="{BLUE}" stroke-width="0.8"/>')
        p.append(f'<text x="{bx+50}" y="286" text-anchor="middle" font-size="10" font-weight="600" fill="{BLUE}">{tag}</text>')

    # Dependency connectors between A, B, C
    p.append(f'<path d="M 102 300 L 102 316 L 320 316 L 320 300" fill="none" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    p.append(f'<line x1="211" y1="300" x2="211" y2="316" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    p.append(f'<text x="211" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="{AMBER}">Shared Dependencies, Resources &amp; Benefit Realization</text>')

    # Standalone Project inside Portfolio
    p.append(f'<rect x="402" y="168" width="138" height="182" rx="8" fill="#ffffff" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="5 3"/>')
    p.append(f'<text x="471" y="192" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">Standalone</text>')
    p.append(f'<text x="471" y="207" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">Project D</text>')
    p.append(f'<text x="471" y="232" text-anchor="middle" class="xs">Temporary endeavor</text>')
    p.append(f'<text x="471" y="247" text-anchor="middle" class="xs">Clear start &amp; end</text>')
    p.append(f'<text x="471" y="262" text-anchor="middle" class="xs">Unique deliverable</text>')
    p.append(f'<rect x="418" y="282" width="106" height="46" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append(f'<text x="471" y="302" text-anchor="middle" class="xs" font-weight="600">e.g., HVAC</text>')
    p.append(f'<text x="471" y="317" text-anchor="middle" class="xs">Retrofit</text>')

    # Right side: Ongoing Operations (distinct from temporary projects!)
    p.append(f'<rect x="572" y="116" width="164" height="248" rx="10" fill="{GREEN_LIGHT}" stroke="{GREEN}" stroke-width="1.8"/>')
    p.append(f'<text x="654" y="140" text-anchor="middle" font-size="12.5" font-weight="700" fill="{GREEN}">OPERATIONS</text>')
    p.append(f'<text x="654" y="156" text-anchor="middle" class="xs" font-weight="600">(Ongoing / Repetitive)</text>')

    ops_items = [
        ("Daily Run-the-Business", "Help desk, payroll, branch shifts"),
        ("Sustains Value", "Maintains what projects deliver"),
        ("No End Date", "Measured by uptime &amp; SLAs"),
    ]
    for i, (h1, h2) in enumerate(ops_items):
        oy = 176 + i * 56
        p.append(f'<rect x="586" y="{oy}" width="136" height="46" rx="6" fill="#ffffff" stroke="{GREEN}" stroke-width="1"/>')
        p.append(f'<text x="654" y="{oy+19}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">{h1}</text>')
        p.append(f'<text x="654" y="{oy+35}" text-anchor="middle" class="xs">{h2}</text>')

    # Handoff arrow from Portfolio/Program to Operations
    p.append(f'<line x1="540" y1="305" x2="570" y2="305" stroke="{GREEN}" stroke-width="2" marker-end="url(#arrow)"/>')

    # Footer strip
    p.append(f'<rect x="24" y="374" width="712" height="26" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append('<text x="380" y="391" text-anchor="middle" class="sm"><tspan font-weight="700">Key rule:</tspan> Projects &amp; Programs are <tspan font-weight="700">temporary</tspan> change engines; once finished, they hand deliverables over to <tspan font-weight="700">Operations</tspan> to sustain value.</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig02_stakeholder_grid() -> str:
    """Power/Interest Stakeholder Quadrant Grid with example Project Beacon roles."""
    w, h = 760, 420
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">Power / Interest Stakeholder Grid (Example: Project Beacon)</text>')
    p.append('<text x="24" y="45" class="sm">Plot every stakeholder by decision authority (Power) and day-to-day stake (Interest) to tailor communication effort.</text>')

    # Grid bounds
    gx, gy, gw, gh = 86, 62, 640, 310
    hw, hh = gw // 2, gh // 2

    # 4 quadrants:
    # Top-Left: High Power, Low Interest -> Keep Satisfied
    p.append(f'<rect x="{gx}" y="{gy}" width="{hw}" height="{hh}" fill="{AMBER_LIGHT}" stroke="{BORDER}" stroke-width="1.4"/>')
    # Top-Right: High Power, High Interest -> Manage Closely
    p.append(f'<rect x="{gx+hw}" y="{gy}" width="{hw}" height="{hh}" fill="{RED_LIGHT}" stroke="{BORDER}" stroke-width="1.4"/>')
    # Bottom-Left: Low Power, Low Interest -> Monitor
    p.append(f'<rect x="{gx}" y="{gy+hh}" width="{hw}" height="{hh}" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.4"/>')
    # Bottom-Right: Low Power, High Interest -> Keep Informed
    p.append(f'<rect x="{gx+hw}" y="{gy+hh}" width="{hw}" height="{hh}" fill="{BLUE_LIGHT}" stroke="{BORDER}" stroke-width="1.4"/>')

    # Quadrant headers
    p.append(f'<text x="{gx+14}" y="{gy+22}" font-size="12" font-weight="700" fill="{AMBER}">KEEP SATISFIED</text>')
    p.append(f'<text x="{gx+14}" y="{gy+37}" class="xs">Brief executive summaries; no surprises</text>')

    p.append(f'<text x="{gx+hw+14}" y="{gy+22}" font-size="12" font-weight="700" fill="{RED}">MANAGE CLOSELY</text>')
    p.append(f'<text x="{gx+hw+14}" y="{gy+37}" class="xs">Active partnership, steering syncs &amp; early escalations</text>')

    p.append(f'<text x="{gx+14}" y="{gy+hh+22}" font-size="12" font-weight="700" fill="{SLATE}">MONITOR (Low Effort)</text>')
    p.append(f'<text x="{gx+14}" y="{gy+hh+37}" class="xs">Newsletter or dashboard; watch for power shifts</text>')

    p.append(f'<text x="{gx+hw+14}" y="{gy+hh+22}" font-size="12" font-weight="700" fill="{BLUE}">KEEP INFORMED</text>')
    p.append(f'<text x="{gx+hw+14}" y="{gy+hh+37}" class="xs">Demos, FAQs, training previews &amp; feedback channels</text>')

    # Axes with arrows
    p.append(f'<line x1="{gx}" y1="{gy+gh}" x2="{gx}" y2="{gy-8}" stroke="{INK}" stroke-width="2" marker-end="url(#arrow)"/>')
    p.append(f'<line x1="{gx}" y1="{gy+gh}" x2="{gx+gw+10}" y2="{gy+gh}" stroke="{INK}" stroke-width="2" marker-end="url(#arrow)"/>')

    # Axis labels
    p.append(f'<text x="26" y="{gy+gh//2}" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}" transform="rotate(-90 26 {gy+gh//2})">POWER / INFLUENCE</text>')
    p.append(f'<text x="72" y="{gy+24}" text-anchor="end" class="xs" font-weight="700">HIGH</text>')
    p.append(f'<text x="72" y="{gy+gh-10}" text-anchor="end" class="xs" font-weight="700">LOW</text>')

    p.append(f'<text x="{gx+gw//2}" y="{gy+gh+34}" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">INTEREST IN PROGRAM OUTCOMES</text>')
    p.append(f'<text x="{gx+18}" y="{gy+gh+18}" class="xs" font-weight="700">LOW</text>')
    p.append(f'<text x="{gx+gw-18}" y="{gy+gh+18}" text-anchor="end" class="xs" font-weight="700">HIGH</text>')

    # Plotted stakeholder pills: (x_frac, y_frac from bottom, label, color)
    dots = [
        # Manage Closely (High P, High I)
        (0.84, 0.86, "Library Director (Sponsor)", RED),
        (0.68, 0.72, "City CIO / IT Security", RED),
        (0.86, 0.60, "Branch Managers (4)", RED),
        # Keep Satisfied (High P, Low I)
        (0.24, 0.82, "City Finance Director", AMBER),
        (0.32, 0.62, "Municipal Procurement Legal", AMBER),
        # Keep Informed (Low P, High I)
        (0.76, 0.36, "Front-Desk Librarians", BLUE),
        (0.65, 0.19, "Local Accessibility Group", BLUE),
        (0.88, 0.14, "Frequent Patrons", BLUE),
        # Monitor (Low P, Low I)
        (0.24, 0.30, "Building Facilities Staff", SLATE),
        (0.30, 0.14, "Local Press (Pre-Launch)", SLATE),
    ]
    for xf, yf, label, col in dots:
        cx = gx + xf * gw
        cy = gy + (1.0 - yf) * gh
        p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.5" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>')
        anchor = "end" if xf > 0.78 else "start"
        dx = -10 if anchor == "end" else 10
        p.append(f'<text x="{cx+dx:.1f}" y="{cy+4:.1f}" text-anchor="{anchor}" font-size="10.5" font-weight="600" fill="{INK}">{escape(label)}</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig03_wbs_tree() -> str:
    """Clean hierarchical WBS tree for Project Beacon showing 100% Rule down to Work Packages."""
    w, h = 760, 415
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">Work Breakdown Structure (WBS) — Project Beacon (Deliverable-Oriented, 100% Rule)</text>')
    p.append('<text x="24" y="45" class="sm">Notice: every box is a concrete noun / deliverable (not a verb list), and child boxes sum to 100% of their parent.</text>')

    # Level 1 root
    rx, ry, rw, rh = 240, 60, 280, 44
    p.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="7" fill="{INK}"/>')
    p.append('<text x="380" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1.0 Project Beacon Program</text>')
    p.append('<text x="380" y="95" text-anchor="middle" font-size="10.5" fill="#cbd5e1">Total Cost Baseline (BAC): $480,000</text>')

    # Spine down to Level 2
    p.append(f'<line x1="380" y1="104" x2="380" y2="124" stroke="{SLATE}" stroke-width="1.8"/>')
    p.append(f'<line x1="105" y1="124" x2="655" y2="124" stroke="{SLATE}" stroke-width="1.8"/>')

    # Level 2 control accounts (4 branches: 1.1 Program Mgmt, 1.2 Cloud Catalog, 1.3 Branch Hardware, 1.4 Training & Launch)
    cols = [
        ("1.1 Program Mgmt", "Governance &amp; Closure", "$30k (embedded)", BLUE, [
            ("1.1.1", "Approved Charter"),
            ("1.1.2", "RAID &amp; Status Reports"),
            ("1.1.3", "Closure &amp; Lessons Pkg"),
        ]),
        ("1.2 Cloud Catalog (A)", "Agile Software Track", "$210,000", GREEN, [
            ("1.2.1", "Migrated Cloud DB"),
            ("1.2.2", "Web &amp; Mobile App"),
            ("1.2.3", "Kiosk Checkout API"),
        ]),
        ("1.3 Hardware Refresh (B)", "Predictive Track", "$180,000", AMBER, [
            ("1.3.1", "Site Survey &amp; Cabling"),
            ("1.3.2", "16 Self-Check Kiosks"),
            ("1.3.3", "Wi-Fi 7 Cutover"),
        ]),
        ("1.4 Staff &amp; Launch (C)", "Hybrid Adoption Track", "$90,000", RED, [
            ("1.4.1", "SOPs &amp; Training Guides"),
            ("1.4.2", "4-Branch Pilot Sign-Off"),
            ("1.4.3", "Public Launch Event"),
        ]),
    ]
    # Note: 1.1 Governance effort is carried within A/B/C control accounts, let's clarify cleanly so 210+180+90=480k!
    cols[0] = ("1.1 Governance", "Program Overhead", "Shared in A/B/C", BLUE, [
        ("1.1.1", "Program Charter"),
        ("1.1.2", "RAID &amp; Change Log"),
        ("1.1.3", "Closure Report"),
    ])

    xs = [24, 206, 388, 570]
    bw = 166
    for idx, (title, sub, budget, col, wps) in enumerate(cols):
        x = xs[idx]
        cx = x + bw / 2
        p.append(f'<line x1="{cx}" y1="124" x2="{cx}" y2="142" stroke="{SLATE}" stroke-width="1.8"/>')
        p.append(f'<rect x="{x}" y="142" width="{bw}" height="56" rx="6" fill="#ffffff" stroke="{col}" stroke-width="2"/>')
        p.append(f'<rect x="{x}" y="142" width="{bw}" height="22" rx="6" fill="{col}"/>')
        p.append(f'<text x="{cx}" y="157" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">{title}</text>')
        p.append(f'<text x="{cx}" y="176" text-anchor="middle" class="xs">{sub}</text>')
        p.append(f'<text x="{cx}" y="191" text-anchor="middle" font-size="10.5" font-weight="700" fill="{col}">{budget}</text>')

        # Vertical trunk to work packages
        trunk_x = x + 14
        p.append(f'<line x1="{trunk_x}" y1="198" x2="{trunk_x}" y2="334" stroke="{BORDER}" stroke-width="1.6"/>')

        for j, (code, name) in enumerate(wps):
            wy = 214 + j * 48
            p.append(f'<line x1="{trunk_x}" y1="{wy+18}" x2="{trunk_x+12}" y2="{wy+18}" stroke="{BORDER}" stroke-width="1.6"/>')
            p.append(f'<rect x="{trunk_x+12}" y="{wy}" width="{bw-26}" height="36" rx="5" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
            p.append(f'<text x="{trunk_x+20}" y="{wy+14}" font-size="10" font-weight="700" fill="{col}">{code}</text>')
            p.append(f'<text x="{trunk_x+20}" y="{wy+29}" font-size="10.5" font-weight="600" fill="{INK}">{name}</text>')

    # Footer legend explaining 100% Rule
    p.append(f'<rect x="24" y="366" width="712" height="36" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append('<text x="380" y="381" text-anchor="middle" class="sm"><tspan font-weight="700">The 100% Rule:</tspan> Every deliverable in the approved scope appears in the WBS, and nothing outside scope sneaks in.</text>')
    p.append('<text x="380" y="396" text-anchor="middle" class="xs">Lowest boxes (1.x.y) are Work Packages—small enough to estimate cost &amp; schedule reliably and assign one clear owner.</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig04_cpm_network_diagram() -> str:
    """CPM Activity-on-Node Network Diagram for Project Beacon (verified by verify_pm_math.py)."""
    w, h = 760, 395
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">Critical Path Method (CPM) Network — Project Beacon (32 Weeks)</text>')
    p.append('<text x="24" y="45" class="sm">Critical Path (red, Float = 0): A &#8594; C &#8594; D &#8594; F &#8594; G &#8594; H = 32 weeks. Software track (B &#8594; E) has 4 weeks of Total Float.</text>')

    # Legend box top-right explaining node layout
    lx, ly = 562, 54
    p.append(f'<rect x="{lx}" y="{ly}" width="174" height="58" rx="5" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'<text x="{lx+87}" y="{ly+15}" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE}">NODE KEY (WEEKS)</text>')
    p.append(f'<line x1="{lx}" y1="{ly+20}" x2="{lx+174}" y2="{ly+20}" stroke="{BORDER}"/>')
    p.append(f'<text x="{lx+10}" y="{ly+34}" font-size="10" fill="{INK}">ES | Dur | EF</text>')
    p.append(f'<text x="{lx+100}" y="{ly+34}" font-size="10" font-weight="700" fill="{RED}">Red = Critical</text>')
    p.append(f'<text x="{lx+10}" y="{ly+50}" font-size="10" fill="{INK}">LS | TF  | LF</text>')
    p.append(f'<text x="{lx+100}" y="{ly+50}" font-size="10" font-weight="700" fill="{BLUE}">Blue = Float</text>')

    # Node definitions matching verify_pm_math.py exactly:
    # (id, label, dur, es, ef, ls, lf, tf, ff, critical, x, y)
    nodes = {
        "A": ("Charter &amp; Arch", 4, 0, 4, 0, 4, 0, 0, True, 24, 178),
        "B": ("Cloud Catalog", 10, 4, 14, 8, 18, 4, 0, False, 152, 92),
        "E": ("App &amp; API Int.", 8, 14, 22, 18, 26, 4, 4, False, 304, 92),
        "C": ("Site Cabling", 6, 4, 10, 4, 10, 0, 0, True, 152, 232),
        "D": ("Kiosk Delivery", 12, 10, 22, 10, 22, 0, 0, True, 280, 232),
        "F": ("Install/Cutover", 4, 22, 26, 22, 26, 0, 0, True, 408, 232),
        "G": ("Pilot &amp; Train", 4, 26, 30, 26, 30, 0, 0, True, 536, 178),
        "H": ("Public Launch", 2, 30, 32, 30, 32, 0, 0, True, 650, 178),
    }
    nw, nh = 100, 74
    # Adjust H width slightly to fit neatly inside 760: 650+94=744
    widths = {k: (92 if k == "H" else 100) for k in nodes}

    def draw_edge(src: str, dst: str, crit: bool) -> None:
        sx = nodes[src][9] + widths[src]
        sy = nodes[src][10] + nh / 2
        dx = nodes[dst][9]
        dy = nodes[dst][10] + nh / 2
        col = RED if crit else BLUE
        mk = "url(#arrow-red)" if crit else "url(#arrow-blue)"
        sw = "2.4" if crit else "1.6"
        if abs(sy - dy) < 2:
            p.append(f'<line x1="{sx}" y1="{sy:.1f}" x2="{dx-3}" y2="{dy:.1f}" stroke="{col}" stroke-width="{sw}" marker-end="{mk}"/>')
        else:
            mx = (sx + dx) / 2
            p.append(f'<path d="M {sx} {sy:.1f} L {mx:.1f} {sy:.1f} L {mx:.1f} {dy:.1f} L {dx-3} {dy:.1f}" fill="none" stroke="{col}" stroke-width="{sw}" marker-end="{mk}"/>')

    edges = [
        ("A", "B", False),
        ("B", "E", False),
        ("E", "G", False),
        ("A", "C", True),
        ("C", "D", True),
        ("D", "F", True),
        ("F", "G", True),
        ("G", "H", True),
    ]
    for s, d, c in edges:
        draw_edge(s, d, c)

    # Draw node boxes
    for nid, (lbl, dur, es, ef, ls, lf, tf, ff, crit, x, y) in nodes.items():
        bw = widths[nid]
        border_col = RED if crit else BLUE
        bg = RED_LIGHT if crit else BLUE_LIGHT
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{nh}" rx="6" fill="#ffffff" stroke="{border_col}" stroke-width="{2.2 if crit else 1.6}"/>')
        # Top row (ES | Dur | EF)
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="21" rx="5" fill="{bg}"/>')
        p.append(f'<line x1="{x}" y1="{y+21}" x2="{x+bw}" y2="{y+21}" stroke="{border_col}" stroke-width="1"/>')
        p.append(f'<line x1="{x}" y1="{y+53}" x2="{x+bw}" y2="{y+53}" stroke="{border_col}" stroke-width="1"/>')
        # Column dividers top & bottom
        c1, c2 = x + bw / 3, x + 2 * bw / 3
        p.append(f'<line x1="{c1:.1f}" y1="{y}" x2="{c1:.1f}" y2="{y+21}" stroke="{border_col}" stroke-width="0.8"/>')
        p.append(f'<line x1="{c2:.1f}" y1="{y}" x2="{c2:.1f}" y2="{y+21}" stroke="{border_col}" stroke-width="0.8"/>')
        p.append(f'<line x1="{c1:.1f}" y1="{y+53}" x2="{c1:.1f}" y2="{y+nh}" stroke="{border_col}" stroke-width="0.8"/>')
        p.append(f'<line x1="{c2:.1f}" y1="{y+53}" x2="{c2:.1f}" y2="{y+nh}" stroke="{border_col}" stroke-width="0.8"/>')

        # Top numbers
        p.append(f'<text x="{x+bw/6:.1f}" y="{y+14}" text-anchor="middle" font-size="10" font-weight="600" fill="{INK}">{es}</text>')
        p.append(f'<text x="{x+bw/2:.1f}" y="{y+14}" text-anchor="middle" font-size="10" font-weight="700" fill="{border_col}">{dur}w</text>')
        p.append(f'<text x="{x+5*bw/6:.1f}" y="{y+14}" text-anchor="middle" font-size="10" font-weight="600" fill="{INK}">{ef}</text>')

        # Middle: ID + Name
        p.append(f'<text x="{x+bw/2:.1f}" y="{y+34}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">{nid}</text>')
        p.append(f'<text x="{x+bw/2:.1f}" y="{y+48}" text-anchor="middle" font-size="10" fill="{SLATE}">{lbl}</text>')

        # Bottom numbers: LS | TF | LF
        p.append(f'<text x="{x+bw/6:.1f}" y="{y+67}" text-anchor="middle" font-size="10" fill="{SLATE}">{ls}</text>')
        p.append(f'<text x="{x+bw/2:.1f}" y="{y+67}" text-anchor="middle" font-size="10" font-weight="700" fill="{border_col}">F={tf}</text>')
        p.append(f'<text x="{x+5*bw/6:.1f}" y="{y+67}" text-anchor="middle" font-size="10" fill="{SLATE}">{lf}</text>')

    # Callout footer
    p.append(f'<rect x="24" y="330" width="712" height="50" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append(f'<text x="38" y="350" font-size="11" font-weight="700" fill="{RED}">Why this diagram matters in Month 4:</text>')
    p.append(f'<text x="245" y="350" class="sm">Activity D (Kiosk Delivery) sits on the Critical Path with <tspan font-weight="700">zero float</tspan>.</text>')
    p.append(f'<text x="38" y="368" class="sm">When the kiosk vendor slips by 3 weeks, the entire launch moves from Week 32 to Week 35 unless we compress F or G. Meanwhile, B has TF=4w (FF=0w) and E has TF=4w (FF=4w).</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig05_risk_heatmap() -> str:
    """5x5 Probability x Impact Risk Matrix with Project Beacon risks R1-R6."""
    w, h = 760, 415
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">5&#215;5 Probability &#215; Impact Risk Matrix — Project Beacon</text>')
    p.append('<text x="24" y="45" class="sm">Risk Score = Probability (1–5) &#215; Impact (1–5). Red risks require immediate mitigation owners and active weekly tracking.</text>')

    # Left: 5x5 matrix
    gx, gy = 96, 68
    cw, ch = 68, 54

    # Color zones by score = prob * impact
    def cell_color(score: int) -> tuple[str, str]:
        if score >= 12:
            return ("#fee2e2", RED)
        if score >= 6:
            return ("#fef3c7", AMBER)
        return ("#dcfce7", GREEN)

    prob_labels = ["5 Very High", "4 High", "3 Medium", "2 Low", "1 Very Low"]
    imp_labels = ["1 Minimal", "2 Minor", "3 Moderate", "4 Major", "5 Severe"]

    for r in range(5):  # r=0 is Prob 5, r=4 is Prob 1
        prob = 5 - r
        y = gy + r * ch
        p.append(f'<text x="{gx-10}" y="{y+ch/2+4:.1f}" text-anchor="end" font-size="10.5" font-weight="600" fill="{SLATE}">{prob_labels[r]}</text>')
        for c in range(5):  # c=0 is Impact 1, c=4 is Impact 5
            imp = c + 1
            x = gx + c * cw
            score = prob * imp
            bg, fg = cell_color(score)
            p.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{bg}" stroke="#ffffff" stroke-width="2" rx="4"/>')
            p.append(f'<text x="{x+cw-7}" y="{y+15}" text-anchor="end" font-size="10" font-weight="700" fill="{fg}" opacity="0.75">{score}</text>')

    # Impact axis labels
    for c, ilbl in enumerate(imp_labels):
        x = gx + c * cw + cw / 2
        p.append(f'<text x="{x:.1f}" y="{gy + 5*ch + 18}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE}">{ilbl}</text>')

    p.append(f'<text x="22" y="{gy + 2.5*ch:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}" transform="rotate(-90 22 {gy + 2.5*ch:.1f})">PROBABILITY</text>')
    p.append(f'<text x="{gx + 2.5*cw:.1f}" y="{gy + 5*ch + 38}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">IMPACT (SCHEDULE / COST / QUALITY)</text>')

    # Plot 6 Project Beacon risks: (id, prob, imp, dx, dy, short_desc, response)
    risks = [
        ("R1", 4, 5, 0, 0, "Kiosk vendor supply-chain delay", "Mitigate + Penalty clause"),
        ("R2", 4, 4, 0, 0, "Legacy catalog data corruption", "Mitigate (dry-run ETL)"),
        ("R3", 3, 4, 0, 0, "Old-branch asbestos / cabling surprise", "Accept w/ contingency"),
        ("R4", 3, 3, 0, 0, "Staff training scheduling overlap", "Mitigate (staggered cohorts)"),
        ("R5", 2, 4, 0, 0, "ADA accessibility audit rework", "Avoid (WCAG check Sprint 2)"),
        ("R6", 2, 2, 0, 0, "Minor launch-day signage print delay", "Accept (digital fallback)"),
    ]
    for rid, prob, imp, dx, dy, _, _ in risks:
        r = 5 - prob
        c = imp - 1
        cx = gx + c * cw + cw / 2 + dx
        cy = gy + r * ch + ch / 2 + 4 + dy
        score = prob * imp
        _, fg = cell_color(score)
        p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="14" fill="{fg}" stroke="#ffffff" stroke-width="2"/>')
        p.append(f'<text x="{cx:.1f}" y="{cy+4:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">{rid}</text>')

    # Right panel: Risk Register legend table
    rx = 456
    p.append(f'<rect x="{rx}" y="{gy}" width="280" height="{5*ch}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.3"/>')
    p.append(f'<text x="{rx+14}" y="{gy+22}" font-size="12" font-weight="700" fill="{INK}">Plotted Program Risks</text>')
    p.append(f'<line x1="{rx+12}" y1="{gy+30}" x2="{rx+268}" y2="{gy+30}" stroke="{BORDER}"/>')

    for i, (rid, prob, imp, _, _, desc, resp) in enumerate(risks):
        ry = gy + 44 + i * 37
        score = prob * imp
        _, fg = cell_color(score)
        p.append(f'<rect x="{rx+12}" y="{ry-11}" width="28" height="20" rx="4" fill="{fg}"/>')
        p.append(f'<text x="{rx+26}" y="{ry+3}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">{rid}</text>')
        p.append(f'<text x="{rx+48}" y="{ry-1}" font-size="10.5" font-weight="700" fill="{INK}">{escape(desc)} ({score})</text>')
        p.append(f'<text x="{rx+48}" y="{ry+13}" font-size="10" fill="{SLATE}">Plan: {escape(resp)}</text>')

    # Bottom zone legend
    p.append(f'<rect x="{rx}" y="{gy + 5*ch + 12}" width="280" height="32" rx="6" fill="#ffffff" stroke="{BORDER}"/>')
    p.append(f'<circle cx="{rx+18}" cy="{gy+5*ch+28}" r="5" fill="{RED}"/><text x="{rx+28}" y="{gy+5*ch+32}" class="xs">12–25 High</text>')
    p.append(f'<circle cx="{rx+108}" cy="{gy+5*ch+28}" r="5" fill="{AMBER}"/><text x="{rx+118}" y="{gy+5*ch+32}" class="xs">6–10 Med</text>')
    p.append(f'<circle cx="{rx+194}" cy="{gy+5*ch+28}" r="5" fill="{GREEN}"/><text x="{rx+204}" y="{gy+5*ch+32}" class="xs">1–5 Low</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig06_evm_scurve() -> str:
    """Earned Value Management (EVM) S-Curve at Month 4 of Project Beacon (verified math)."""
    w, h = 760, 425
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">Earned Value Management (EVM) S-Curve — Project Beacon (Month 4 Review)</text>')
    p.append('<text x="24" y="45" class="sm">BAC = $480k. At Month 4: PV = $240k, EV = $210k, AC = $230k  &#8594;  SPI = 0.88, CPI = 0.91, Forecast EAC = $525.7k.</text>')

    # Chart area
    cx0, cy0, cw, ch = 82, 66, 460, 275
    max_m = 9.0  # Months 0..9 (so 8.75 slip fits cleanly)
    max_v = 560.0  # $0k .. $560k

    def px(m: float) -> float:
        return cx0 + (m / max_m) * cw

    def py(k: float) -> float:
        return cy0 + ch - (k / max_v) * ch

    # Grid lines (every $80k)
    for kv in range(0, 561, 80):
        y = py(kv)
        p.append(f'<line x1="{cx0}" y1="{y:.1f}" x2="{cx0+cw}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        p.append(f'<text x="{cx0-10}" y="{y+4:.1f}" text-anchor="end" font-size="10.5" fill="{SLATE}">${kv}k</text>')

    # Month ticks 0..9
    for m in range(0, 10):
        x = px(m)
        p.append(f'<line x1="{x:.1f}" y1="{cy0}" x2="{x:.1f}" y2="{cy0+ch}" stroke="#f1f5f9" stroke-width="1"/>')
        p.append(f'<text x="{x:.1f}" y="{cy0+ch+18}" text-anchor="middle" font-size="10.5" fill="{SLATE}">M{m}</text>')

    # Axes
    p.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0}" y2="{cy0+ch}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<line x1="{cx0}" y1="{cy0+ch}" x2="{cx0+cw}" y2="{cy0+ch}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<text x="{cx0+cw/2:.1f}" y="{cy0+ch+38}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">PROGRAM TIMELINE (MONTHS)</text>')
    p.append(f'<text x="22" y="{cy0+ch/2:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}" transform="rotate(-90 22 {cy0+ch/2:.1f})">CUMULATIVE COST ($K)</text>')

    # Status Date vertical line at Month 4
    m4x = px(4)
    p.append(f'<line x1="{m4x:.1f}" y1="{cy0}" x2="{m4x:.1f}" y2="{cy0+ch}" stroke="{SLATE}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    p.append(f'<rect x="{m4x-46:.1f}" y="{cy0+4}" width="92" height="19" rx="4" fill="{INK}"/>')
    p.append(f'<text x="{m4x:.1f}" y="{cy0+17}" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Status Date (M4)</text>')

    # BAC horizontal reference at $480k
    y_bac = py(480)
    p.append(f'<line x1="{cx0}" y1="{y_bac:.1f}" x2="{px(8.75):.1f}" y2="{y_bac:.1f}" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    p.append(f'<text x="{cx0+8}" y="{y_bac-5:.1f}" font-size="10.5" font-weight="700" fill="{BLUE}">BAC = $480k (Cost Baseline)</text>')

    # Curves (verified in verify_pm_math.py)
    pv_pts = [(0, 0), (1, 30), (2, 85), (3, 160), (4, 240), (5, 325), (6, 405), (7, 455), (8, 480)]
    ev_pts = [(0, 0), (1, 30), (2, 82), (3, 148), (4, 210)]
    ac_pts = [(0, 0), (1, 29), (2, 86), (3, 158), (4, 230)]
    # Typical EAC forecast from M4 AC ($230k) to M8.75 ($525.7k)
    eac_pts = [(4, 230), (5.5, 332), (7.0, 434), (8.75, 525.7)]

    def poly(pts: list[tuple[float, float]]) -> str:
        return " ".join(f"{px(m):.1f},{py(v):.1f}" for m, v in pts)

    # PV line (Blue)
    p.append(f'<polyline points="{poly(pv_pts)}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
    # AC line (Red)
    p.append(f'<polyline points="{poly(ac_pts)}" fill="none" stroke="{RED}" stroke-width="2.6"/>')
    # EV line (Green)
    p.append(f'<polyline points="{poly(ev_pts)}" fill="none" stroke="{GREEN}" stroke-width="2.8"/>')
    # Forecast EAC dashed line (Red dashed)
    p.append(f'<polyline points="{poly(eac_pts)}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')

    # Dots at M4 and endpoints
    p.append(f'<circle cx="{px(4):.1f}" cy="{py(240):.1f}" r="4.5" fill="{BLUE}" stroke="#ffffff" stroke-width="1.5"/>')
    p.append(f'<circle cx="{px(4):.1f}" cy="{py(230):.1f}" r="4.5" fill="{RED}" stroke="#ffffff" stroke-width="1.5"/>')
    p.append(f'<circle cx="{px(4):.1f}" cy="{py(210):.1f}" r="4.5" fill="{GREEN}" stroke="#ffffff" stroke-width="1.5"/>')
    p.append(f'<circle cx="{px(8):.1f}" cy="{py(480):.1f}" r="4.5" fill="{BLUE}" stroke="#ffffff" stroke-width="1.5"/>')
    p.append(f'<circle cx="{px(8.75):.1f}" cy="{py(525.7):.1f}" r="5" fill="{RED}" stroke="#ffffff" stroke-width="1.5"/>')

    # Annotations on chart
    p.append(f'<text x="{px(8.75)-6:.1f}" y="{py(525.7)-10:.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{RED}">EAC = $525.7k (M8.75)</text>')
    p.append(f'<text x="{px(4)+8:.1f}" y="{py(240)-4:.1f}" font-size="10" font-weight="700" fill="{BLUE}">PV $240k</text>')
    p.append(f'<text x="{px(4)+8:.1f}" y="{py(230)+4:.1f}" font-size="10" font-weight="700" fill="{RED}">AC $230k</text>')
    p.append(f'<text x="{px(4)+8:.1f}" y="{py(210)+11:.1f}" font-size="10" font-weight="700" fill="{GREEN}">EV $210k</text>')

    # Right-side KPI Scorecard
    kx, ky, kw, kh = 558, 66, 178, 275
    p.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.3"/>')
    p.append(f'<text x="{kx+12}" y="{ky+22}" font-size="12" font-weight="700" fill="{INK}">Month 4 Scorecard</text>')
    p.append(f'<line x1="{kx+10}" y1="{ky+30}" x2="{kx+kw-10}" y2="{ky+30}" stroke="{BORDER}"/>')

    kpis = [
        ("SV = EV - PV", "-$30,000", "Behind schedule", RED),
        ("CV = EV - AC", "-$20,000", "Over budget", RED),
        ("SPI = EV / PV", "0.875 (0.88)", "87.5% pace", AMBER),
        ("CPI = EV / AC", "0.913 (0.91)", "$0.91 value / $1", AMBER),
        ("EAC = BAC / CPI", "$525,714", "Typical forecast", RED),
        ("VAC = BAC - EAC", "-$45,714", "Projected overrun", RED),
        ("TCPI (to BAC)", "1.08", "Efficiency needed", BLUE),
    ]
    for i, (name, val, note, col) in enumerate(kpis):
        ry = ky + 48 + i * 32
        p.append(f'<text x="{kx+12}" y="{ry}" font-size="10" font-weight="600" fill="{SLATE}">{name}</text>')
        p.append(f'<text x="{kx+kw-12}" y="{ry}" text-anchor="end" font-size="11" font-weight="700" fill="{col}">{val}</text>')
        p.append(f'<text x="{kx+12}" y="{ry+12}" font-size="9.8" fill="{MUTED}">{note}</text>')

    # Bottom Legend strip
    p.append(f'<rect x="24" y="388" width="712" height="26" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append(f'<line x1="42" y1="401" x2="66" y2="401" stroke="{BLUE}" stroke-width="3"/><text x="72" y="405" class="xs">PV (Planned Value)</text>')
    p.append(f'<line x1="196" y1="401" x2="220" y2="401" stroke="{GREEN}" stroke-width="3"/><text x="226" y="405" class="xs">EV (Earned Value)</text>')
    p.append(f'<line x1="348" y1="401" x2="372" y2="401" stroke="{RED}" stroke-width="3"/><text x="378" y="405" class="xs">AC (Actual Cost)</text>')
    p.append(f'<line x1="494" y1="401" x2="518" y2="401" stroke="{RED}" stroke-width="2" stroke-dasharray="5 3"/><text x="524" y="405" class="xs">EAC Forecast (BAC / CPI)</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig07_pmp_2026_roadmap() -> str:
    """2026 PMP Exam Blueprint (33%/41%/26%; 180 Qs, 240 min) + Eligibility & 10-Week Roadmap."""
    w, h = 760, 420
    p: list[str] = []

    p.append('<text x="24" y="28" class="title">2026 PMP Exam Blueprint (Effective July 9, 2026) &amp; 10-Week Study Roadmap</text>')
    p.append('<text x="24" y="45" class="sm">Aligned with PMBOK Guide 8th Edition &amp; 2026 ECO: 180 questions (170 scored + 10 pretest) &#183; 240 minutes &#183; Two 10-min breaks.</text>')

    # Top panel: Domain Weighting Bar (33% People, 41% Process, 26% Business Environment)
    bx, by, bw, bh = 24, 62, 712, 46
    w_people = bw * 0.33
    w_proc = bw * 0.41
    w_biz = bw * 0.26

    p.append(f'<rect x="{bx}" y="{by}" width="{w_people:.1f}" height="{bh}" rx="6" fill="{BLUE}"/>')
    p.append(f'<text x="{bx + w_people/2:.1f}" y="{by+20}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">PEOPLE — 33%</text>')
    p.append(f'<text x="{bx + w_people/2:.1f}" y="{by+36}" text-anchor="middle" font-size="10" fill="#dbeafe">Teams, conflict, servant leadership</text>')

    x2 = bx + w_people + 2
    p.append(f'<rect x="{x2:.1f}" y="{by}" width="{w_proc-4:.1f}" height="{bh}" rx="6" fill="{GREEN}"/>')
    p.append(f'<text x="{x2 + (w_proc-4)/2:.1f}" y="{by+20}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">PROCESS — 41%</text>')
    p.append(f'<text x="{x2 + (w_proc-4)/2:.1f}" y="{by+36}" text-anchor="middle" font-size="10" fill="#dcfce7">Predictive, Agile, Hybrid, EVM, risk &amp; change</text>')

    x3 = bx + w_people + w_proc + 2
    p.append(f'<rect x="{x3:.1f}" y="{by}" width="{w_biz-2:.1f}" height="{bh}" rx="6" fill="{AMBER}"/>')
    p.append(f'<text x="{x3 + (w_biz-2)/2:.1f}" y="{by+20}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">BUSINESS ENV — 26%</text>')
    p.append(f'<text x="{x3 + (w_biz-2)/2:.1f}" y="{by+36}" text-anchor="middle" font-size="10" fill="#fef3c7">Strategy, value, governance, AI</text>')

    # Middle panel: Two Eligibility Tracks side by side
    ey = 124
    p.append(f'<rect x="24" y="{ey}" width="346" height="86" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.3"/>')
    p.append(f'<text x="38" y="{ey+20}" font-size="11.5" font-weight="700" fill="{BLUE}">Track 1: 4-Year University Degree</text>')
    p.append(f'<text x="38" y="{ey+39}" class="sm">&#8226; <tspan font-weight="700">36 months</tspan> leading/directing projects</text>')
    p.append(f'<text x="38" y="{ey+56}" class="sm">&#8226; <tspan font-weight="700">35 contact hours</tspan> PM education (or active CAPM)</text>')
    p.append(f'<text x="38" y="{ey+73}" class="xs">Non-overlapping months; check pmi.org for rolling window</text>')

    p.append(f'<rect x="390" y="{ey}" width="346" height="86" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.3"/>')
    p.append(f'<text x="404" y="{ey+20}" font-size="11.5" font-weight="700" fill="{GREEN}">Track 2: High School / Associate&#39;s Degree</text>')
    p.append(f'<text x="404" y="{ey+39}" class="sm">&#8226; <tspan font-weight="700">60 months</tspan> leading/directing projects</text>')
    p.append(f'<text x="404" y="{ey+56}" class="sm">&#8226; <tspan font-weight="700">35 contact hours</tspan> PM education (or active CAPM)</text>')
    p.append(f'<text x="404" y="{ey+73}" class="xs">Not there yet? Start with CAPM (zero experience needed!)</text>')

    # Bottom panel: 10-Week Study Roadmap (4 phases)
    ry = 228
    p.append(f'<text x="24" y="{ry}" font-size="12.5" font-weight="700" fill="{INK}">Your 10-Week Study Roadmap (8–10 Hours / Week)</text>')

    phases = [
        ("Weeks 1–3", "Foundation &amp; 35 Hours", BLUE, [
            "Complete 35-hr course",
            "Read PMBOK 8 &amp; Agile",
            "Submit PMP application",
        ]),
        ("Weeks 4–6", "Domains &amp; Formulas", GREEN, [
            "Drill People/Process/Biz",
            "Master CPM, PERT, EVM",
            "Daily 30-Q domain sets",
        ]),
        ("Weeks 7–9", "Full 180-Q Mocks", AMBER, [
            "3–4 timed 4-hr mocks",
            "Log every missed Q",
            "Target 75%+ consistently",
        ]),
        ("Week 10", "Mindset &amp; Exam Day", RED, [
            "Review error notebook",
            "Rest 24h before exam",
            "Pass &amp; earn 60 PDUs/3y",
        ]),
    ]
    pw = 166
    for i, (wks, title, col, bullets) in enumerate(phases):
        x = 24 + i * 182
        py0 = ry + 14
        p.append(f'<rect x="{x}" y="{py0}" width="{pw}" height="122" rx="8" fill="#ffffff" stroke="{col}" stroke-width="1.8"/>')
        p.append(f'<rect x="{x}" y="{py0}" width="{pw}" height="28" rx="7" fill="{col}"/>')
        p.append(f'<text x="{x+pw/2}" y="{py0+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">{wks}</text>')
        p.append(f'<text x="{x+pw/2}" y="{py0+46}" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">{title}</text>')
        for j, b in enumerate(bullets):
            p.append(f'<text x="{x+12}" y="{py0+68 + j*18}" font-size="10.2" fill="{SLATE}">&#8226; {b}</text>')
        if i < 3:
            p.append(f'<line x1="{x+pw}" y1="{py0+60}" x2="{x+pw+14}" y2="{py0+60}" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#arrow)"/>')

    # Footer note
    p.append(f'<rect x="24" y="382" width="712" height="26" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append('<text x="380" y="399" text-anchor="middle" class="xs">PMI, PMP, CAPM, PgMP &amp; PMBOK are registered marks of the Project Management Institute. Always verify current exam fees &amp; rules at pmi.org.</text>')

    return svg_wrap(w, h, "\n".join(p))


GENERATORS = {
    "fig01_portfolio_program_project.svg": fig01_portfolio_program_project,
    "fig02_stakeholder_grid.svg": fig02_stakeholder_grid,
    "fig03_wbs_tree.svg": fig03_wbs_tree,
    "fig04_cpm_network_diagram.svg": fig04_cpm_network_diagram,
    "fig05_risk_heatmap.svg": fig05_risk_heatmap,
    "fig06_evm_scurve.svg": fig06_evm_scurve,
    "fig07_pmp_2026_roadmap.svg": fig07_pmp_2026_roadmap,
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for fname, fn in GENERATORS.items():
        svg = fn()
        dest = OUT / fname
        dest.write_text(svg, encoding="utf-8")
        print(f"Wrote {dest.name} ({len(svg):,} bytes)")
    print(f"Generated {len(GENERATORS)} SVG figures in {OUT}")


if __name__ == "__main__":
    main()
