# Requirements — baseline v1.0 (reconstructed)

Project office-app / DISC-001 / P01

RECONSTRUCTION — independent reconciliation required. The exact approved v1.0 tables were not retrievable; the earlier discovery draft (FR-001–014, NFR-001–012, AC-001–015), later explicit stakeholder decisions and approved baseline summary were recovered. Existing draft identifiers and intent are retained where possible; expanded IDs, test wording, mappings and roadmap are proposed normalization, not a verbatim copy or newly approved scope. Resolve any discrepancy with Product Owner before merge/completion. No application tests executed.

## Scope
Personal and public use; production-grade advanced mobile Office editing; Android 10+ phones/tablets; strict offline operation with no INTERNET permission, remote document processing, ads, analytics or mandatory online authentication. Premium iOS-inspired unified workspace and light/dark/system themes. Open-source/license-compatible preferred, no paid SDK/service without explicit approval. Phased production-quality features; no simulated production functionality. Full PDF text/image editing and full native DOC/XLS/PPT editing/saving remain targets requiring engine validation, not silently reduced scope.

## Functional requirements
| ID | Module | Scope | Requirement |
|---|---|---|---|
| FR-001 | Documents | Core | DOCX create/edit/save; advanced text, styles, tables, images, headers/footers, page layout, undo/redo. |
| FR-002 | Spreadsheets | Core | XLSX create/edit/save; cell CRUD, formulas, filters, sorting, charts, worksheets, formatting. |
| FR-003 | Presentations | Core | PPTX create/edit/save; slides, layouts, text, images, shapes, presentation mode. |
| FR-004 | PDF | Core + feasibility gate | View, create, annotate, merge, split, rotate, reorder/delete pages; full existing text/image content editing required as target and must be proved, not replaced by annotations. |
| FR-005 | CSV/TXT | Core | CSV row/column CRUD, filters, sorting, export; TXT create/edit/save; preserve encoding and delimiters. |
| FR-006 | File manager | Core | Unified workspace; create, open, rename, copy, move, search, share and delete authorized files with confirmation. |
| FR-007 | Conversion | Phased | Offline supported Office-to-PDF, spreadsheet-to-CSV and other approved conversions; report fidelity; conversion is not native legacy editing. |
| FR-008 | Recovery | Core | Autosave, undo/redo, crash recovery and safe saves. |
| FR-009 | Appearance | Core | Premium iOS-inspired UI with light, dark and system themes; responsive phone/tablet workspace. |
| FR-010 | Privacy | Core | Strictly offline; no INTERNET permission, remote processing, analytics, ads or mandatory login/authentication. |
| FR-011 | Scanner | Phased | Camera scanning, cropping, perspective correction, multi-page PDF generation. |
| FR-012 | OCR | Phased | Offline extraction and export of recognized text; report supported languages and accuracy. |
| FR-013 | Security | Core + phased | Secure local handling; evaluate optional biometric app lock and protected documents; no mandatory online auth. |
| FR-014 | Printing | Phased | Android local printing and explicit document sharing without app network access. |
| FR-015 | Legacy Office | Feasibility gate | Evaluate native DOC/XLS/PPT opening, full editing and saving; test round trips; no conversion-only downgrade without explicit approval. |
| FR-016 | OpenDocument | Feasibility gate | Evaluate ODT/ODS/ODP native edit/save and fidelity; confirm scope and limitations during planning. |
| FR-017 | Fidelity and integrity | Core | Validate formats and round-trip fidelity; safe error handling and warnings for unsupported or lossy operations. |
| FR-018 | Production artifacts | Core | GitHub Actions builds APK/AAB with secure signing, reproducible toolchain, verified installability; no placeholder production features. |

## Nonfunctional requirements
| ID | Area | Requirement |
|---|---|---|
| NFR-001 | Availability | Core operations in airplane mode. |
| NFR-002 | Privacy | No INTERNET permission, unauthorized transmission, remote processing, telemetry, ads or mandatory online auth. |
| NFR-003 | Integrity | Failed saves never corrupt originals. |
| NFR-004 | Performance | Cold startup target within 3 seconds on agreed reference device (earlier draft); confirm device, thresholds and resource budgets in PLAN-001. |
| NFR-005 | Compatibility | Android 10+ phones/tablets. |
| NFR-006 | Usability | Responsive phone/tablet layouts and touch interactions. |
| NFR-007 | Accessibility | TalkBack, scalable text, contrast and focus order. |
| NFR-008 | Maintainability | Modular independently testable components; documented interfaces. |
| NFR-009 | Security | Validate malformed files; enforce storage permissions and least privilege. |
| NFR-010 | Reliability | Recover unsaved changes after unexpected termination. |
| NFR-011 | Licensing | Prefer open-source and license-compatible dependencies; no paid SDK/services without explicit approval; verify distribution obligations. |
| NFR-012 | Storage | Access only user-authorized files/directories. |
| NFR-013 | Build reproducibility | Pinned toolchain, secure signing and CI APK/AAB artifacts. |
| NFR-014 | Interoperability | Representative fixtures and independent readers; explicitly disclose unsupported features. |
| NFR-015 | Production quality | Phased releases meet approved acceptance/security criteria; no placeholders; no release without gates. |

## Acceptance criteria (specified, not executed)
- AC-001: Create, edit, save and reopen DOCX with text/images/tables.
- AC-002: Edit XLSX values/formulas; verify recalculation.
- AC-003: Create PPTX, insert/rearrange slides, reopen.
- AC-004: Merge, split, annotate and reorder PDF pages.
- AC-005: Edit CSV without corrupting quoting, delimiters or encoding.
- AC-006: All supported core operations pass in airplane mode.
- AC-007: Saved representative documents reopen in independent compatible editors without repair warnings; record fidelity limitations.
- AC-008: Forced termination recovers last autosave checkpoint.
- AC-009: Light/dark/system modes apply consistently.
- AC-010: Unauthorized storage access rejected; denied/revoked permissions handled safely.
- AC-011: Interrupted save preserves previous valid document.
- AC-012: Malformed/unsupported files produce controlled errors.
- AC-013: Signed APK installs and runs on supported Android devices; CI produces APK/AAB using documented toolchain.
- AC-014: No unresolved critical security/data-loss defects.
- AC-015: Cold startup meets agreed reference-device performance target; profile memory/rendering/large files.
- AC-016: DOCX advanced styles, headers/footers, layout and undo/redo round trip.
- AC-017: XLSX filters/sorting/charts/multi-sheet formatting and formulas round trip.
- AC-018: PPTX layouts, shapes/images, presentation rendering and edits round trip.
- AC-019: Create PDF; rotate/delete pages; validate output in independent viewer.
- AC-020: POC edits existing PDF text and images and reopens saved file; report actual object-level capability/fidelity and limitations; annotations not equivalent.
- AC-021: TXT/CSV create/edit/save/reopen; preserve encoding and intended row/column changes.
- AC-022: Authorized workspace CRUD/search/rename/move/copy/delete works; confirm destructive operations.
- AC-023: Supported conversions run offline; outputs valid; report loss/unsupported pairs.
- AC-024: Android 10+ phone/tablet orientation, responsive touch, themes, TalkBack, contrast and scalable text verified.
- AC-025: Merged manifest has no INTERNET permission; inspect dependencies/runtime for no analytics, ads, remote processing or auth; operate offline.
- AC-026: Scan multi-page document locally; crop/correct perspective; export valid PDF.
- AC-027: Run OCR locally on representative fixtures; report languages, accuracy and limitations; thresholds set in planning.
- AC-028: Audit licenses, paid dependencies, modularity, secure signing, pinned builds and production completeness.
- AC-029: Print using Android supported local mechanism; explicitly share via user action; app has no network access.
- AC-030: POCs open/edit/save original DOC/XLS/PPT natively and evaluate ODT/ODS/ODP; compare independent readers; document limitations, licensing and alternatives; any legacy downgrade needs explicit approval.

## User journeys
- Launch offline, authorize storage, browse/create/open, edit, save safely, reopen, optionally export/print/share.
- Edit representative documents, spreadsheets and slides; verify fidelity; disclose unsupported features before loss.
- View/create/annotate/manipulate PDF; full existing text/image editing remains a target.
- Scan and OCR locally, convert/export; recover interrupted edits and change themes.

## Proposed R0–R6 roadmap for reconciliation (not approved architecture)
R0 engine/format/licensing feasibility and architecture; R1 workspace/offline foundation; R2 modern document/spreadsheet/presentation editors; R3 PDF utilities and content editing after feasibility; R4 scanning/OCR/conversion/printing/sharing; R5 legacy/OpenDocument capability subject to feasibility and explicit scope decision; R6 production validation and release. Exact original phase allocations unavailable; PLAN-001 must confirm milestones without dropping targets. Each feature release must be production-quality and gated.

## Approval
2026-12-12 Product Owner: “APPROVE DISC-001 BASELINE v1.0. Proceed with the GitHub documentation commit, feature branch and pull request. Preserve independent review and completion gates, then prepare PLAN-001 for activation.”
Scope approval recorded. Independent review and final task acceptance pending; no G2–G5 approval.
