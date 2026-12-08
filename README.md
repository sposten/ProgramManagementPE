# ProgramManagementPE — The "Pro Enough" Guide to Project & Program Management

A warm, zero-gatekeeping, deeply practical guide to project management, multi-project program leadership, Agile/Hybrid delivery, and the 2026 PMP certification roadmap.

## Files in This Repository

- **[`pro-enough-program-management-guide.md`](pro-enough-program-management-guide.md)** — Full Markdown source (with 7 custom SVG figures, 7 Mermaid diagrams, verified EVM/CPM/PERT tables, hands-on exercises, and 10 mini-PMP practice questions).
- **[`pro-enough-program-management-guide.html`](pro-enough-program-management-guide.html)** — Standalone, offline, print-ready HTML handout (rebuilt via `build_guide.py`).
- **[`pro-enough-program-management-guide.pdf`](pro-enough-program-management-guide.pdf)** — Ready-to-share Letter-size PDF version (rebuilt via `build_guide.py`).
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/verify_pm_math.py`](code/verify_pm_math.py)** — Zero-dependency Python verification script checking every CPM, PERT, EVM, Communication Channels, and Business Case calculation in the guide.

## What's Inside

1. **Part 1: What Project & Program Managers Actually Do** — Why great ideas fail in the seams (90-second history from Gantt & Polaris/PERT to Agile & Hybrid), Project vs. Program vs. Portfolio vs. Operations, Iron Triangle plus Value & Outcomes, Predictive/Agile/Hybrid lifecycles without dogma, PMBOK Guide 8th Edition (6 Principles, 7 Performance Domains, 5 Focus Areas) & the 2026 Business Environment shift, and the career ladder (CAPM, PM/TPM, PMP, PgMP).
2. **Part 2: Initiating, Chartering & Aligning People** — Business cases, ROI/Payback/NPV/IRR/BCR & Benefits Realization, 1-page Charters that protect your authority, Stakeholder Registers & Power/Interest Grids, RACI matrices, the `n(n-1)/2` communication channels formula, honest executive RAG status reports, and leading without authority (Servant Leadership, Tuckman's stages, conflict styles & psychological safety).
3. **Part 3: Planning Scope, Schedule, Cost & Risk** — Requirements, MoSCoW, Scope Baselines & stopping Gold Plating/Scope Creep, deliverable-oriented WBS trees (100% Rule), dependencies (`FS`/`SS`/`FF`/`SF`), Three-Point PERT estimating, step-by-step Critical Path Method (Forward/Backward Pass, Total & Free Float, Crashing vs. Fast-Tracking), Contingency vs. Management Reserves, RAID logs & 5×5 Risk Heatmaps, QA vs. QC, Cost of Quality, and Fixed-Price vs. T&M vs. Cost-Reimbursable contracts.
4. **Part 4: Executing, Hybrid Delivery, Program Governance & Earned Value** — Lean meeting cadences & action-item hygiene, Agile backlogs/sprints/velocity/burnups blended inside fixed-date programs, Integrated Change Control & CCBs, painless Earned Value Management (`PV`, `EV`, `AC`, `SV`, `CV`, `SPI`, `CPI`, `EAC`, `ETC`, `VAC`, `TCPI`), cross-project Give/Get dependency maps & Stage Gates, and using modern tools & AI assistants without losing human accountability.
5. **Part 5: Running Project — Leading "Project Beacon"** — End-to-end walkthrough leading a \$480,000, 8-month, three-track City Library Modernization Program (Agile Cloud Catalog + Predictive Hardware Refresh + Hybrid Staff Launch) through Chartering, WBS & CPM, RAID log setup, a Month 4 EVM health check after a 3-week vendor slip, Change Request CR-04 recovery, and formal closure & benefits handoff.
6. **Part 6: Troubleshooting & Your Practical Roadmap to the PMP** — Diagnostic emergency playbook ("My Project Is Going Off the Rails"), choosing CAPM vs. PMP vs. PgMP and audit-proofing your application, inside the July 9, 2026 PMP exam (33% People / 41% Process / 26% Business Environment; 180 Qs, 240 min) and mastering the PMI Mindset, plus a 10-week study schedule and 60-PDU renewal guide.
7. **Appendix A:** Complete Project & Program Management & 2026 PMP Formula Cheat Sheet.
8. **Appendix B:** Complete A–Z Glossary of PM, Agile, Program & PMP terms.
9. **Appendix C:** Where to Learn More (PMI.org, PMBOK 8th Edition, Agile Practice Guide, classic books & prep resources).
10. **Appendix D:** Worked Answers to the *Try It Yourself* exercises plus 10 Mini-PMP Mindset Practice Questions with full explanations.

## Build

Verify the math, regenerate the SVG figures, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 code/verify_pm_math.py
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-program-management-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-program-management-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
