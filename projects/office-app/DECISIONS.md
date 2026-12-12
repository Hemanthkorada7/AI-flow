# Decisions — DISC-001 baseline v1.0
The user's Q1–Q9 choices were supplied on 2026-12-12. The user subsequently approved baseline v1.0 on 2026-12-12. Independent review and merge are separate outstanding gates.

| ID | Decision | Status |
|---|---|---|
| D-001 | Personal and public audience | User-confirmed direction |
| D-002 | Strictly offline; no INTERNET permission, telemetry, ads, remote processing or mandatory login | User-confirmed |
| D-003 | Advanced mobile Office editing | User-confirmed |
| D-004 | Evaluate native DOC/XLS/PPT write; no silent conversion downgrade | User-confirmed target, feasibility open |
| D-005 | Full PDF content editing plus annotations/pages/creation; validate capability | User-confirmed target, feasibility open |
| D-006 | Open-source/license-compatible preference; paid SDK/services require approval | User-confirmed |
| D-007 | Scanner, OCR, conversion, printing and sharing | User-confirmed |
| D-008 | Phased production-quality releases | User-confirmed |
| D-009 | Android 10+, phones/tablets | User-confirmed |
| D-010 | Light/dark/system iOS-inspired UI, unified workspace, integrity, recovery, least privilege, modularity, no fake editors, CI APK/AAB | User-confirmed |
| D-011 | Local engine candidates, Android UI stack, ABI and license selection | Pending P02; no engine approved |
| D-012 | R0–R6 ordering, proposed performance/autosave targets, English OCR, optional biometric lock, TXT/ODF scope retained from discovery | Stakeholder-approved planning defaults; detailed architecture validation pending |
| D-013 | Public first-release boundary, signing custody, test corpus, size budgets and OCR additional languages | Open for P02 and release approval |

Rejected directions: cloud-required editing, remote processing, network-first design, silent loss or conversion-only replacement of native legacy format goal, unapproved paid SDK. Server-based editing is incompatible with strict offline requirement. Native vs embedded engine remains open. No actual costs incurred, no production release authorized.

## Approval evidence

Date: 2026-12-12. Actor: project stakeholder in ChatGPT. Exact approval:

> APPROVE DISC-001 BASELINE v1.0. Proceed with the GitHub documentation commit, feature branch and pull request. Preserve independent review and completion gates, then prepare PLAN-001 for activation.

Scope: documentation commit and feature branch / pull request only. Independent review, CI validation, merge and task completion are not implied by this approval. No engine selection, paid service, public release or deployment is authorized.

## P02 candidate ADRs (proposed only)
ADR-001 Compose shell + embedded engine approach vs custom format libraries: prefer evaluation of embedded Office engine with separate PDF/OCR adapters; no engine selected. ADR-002 SAF user grant and transactional private copy/journal; default save-as where atomicity unproven. ADR-003 local Room metadata, no backend or cloud. ADR-004 min API29, proposed target/compile 36, arm64 + x86_64 evaluation. ADR-005 preserve legacy original-format write and true PDF edits as mandatory gated targets. ADR-006 per-phase release gates; no public first-release boundary selected. ADR-007 proposed budgets/corpus in architecture; not measured or approved. All require G2, with U01–U10 still open. No paid SDK authorized.
