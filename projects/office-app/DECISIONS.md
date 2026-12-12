# Decisions — DISC-001

2026-12-12 Product Owner: “APPROVE DISC-001 BASELINE v1.0. Proceed with the GitHub documentation commit, feature branch and pull request. Preserve independent review and completion gates, then prepare PLAN-001 for activation.”

| Decision | Approved direction | Excluded / unresolved |
|---|---|---|
| Q1 | Personal and public use | Neither audience excluded |
| Q2 | Strictly offline, no INTERNET permission | No cloud, analytics, ads or mandatory online auth |
| Q3 | Advanced editing comparable to mobile Office suites | Basic viewing alone insufficient |
| Q4 | Evaluate full native DOC/XLS/PPT editing and saving | No silent conversion-only downgrade; prove limitations and alternatives |
| Q5 | Full PDF content editing including existing text/images, annotation, page operations, creation | Validate actual engine capabilities; no annotation-only substitute |
| Q6 | Prefer open-source/license-compatible dependencies | Paid SDK/service requires explicit approval |
| Q7 | Scanning, offline OCR, conversion, printing, sharing | No remote processing |
| Q8 | Phased production-quality releases | No placeholder releases |
| Q9 | Android 10+ phones/tablets | No increased minimum OS without approval |
| Additional | Premium iOS-inspired UI, light/dark/system themes, unified workspace, CRUD/fidelity/recovery, CI artifacts | Engine, frameworks, licensing and exact milestones remain unapproved |

RECONSTRUCTION — independent reconciliation required. The exact approved v1.0 tables were not retrievable; the earlier discovery draft (FR-001–014, NFR-001–012, AC-001–015), later explicit stakeholder decisions and approved baseline summary were recovered. Existing draft identifiers and intent are retained where possible; expanded IDs, test wording, mappings and roadmap are proposed normalization, not a verbatim copy or newly approved scope. Resolve any discrepancy with Product Owner before merge/completion. No application tests executed.

P02 to evaluate candidate engines, native legacy and PDF feasibility, licensing/distribution, fidelity corpus, offline Android storage/printing, OCR, performance, app size, build/signing, threat model and recovery. Compare options and tradeoffs; seek G2 approval before implementation. No production release approved.
