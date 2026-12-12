# DISC-001 — Office App requirements baseline v1.0
Status: Stakeholder-approved v1.0 (2026-12-12); independent review and canonical merge pending.
Date: 2026-12-12. Owner: P01. Product ID: office-app.

## Product vision and users
An advanced, completely offline Android office suite for personal and public users. Users include students, professionals, and general document users (proposed personas, not a limitation). No application accounts or server-side roles. Device owner/user accesses only authorized documents. Android 10/API 29 minimum; phone and tablet; APK and AAB distribution. Public distribution does not imply that Play Store publication is authorized.

## Scope and classification
M = mandatory product requirement; P = mandatory roadmap capability, phased after initial release; U = mandatory target under feasibility gate, not silently removed or promised without evidence. Phases below are proposed release boundaries, not approved implementation plans. A release may claim only explicitly supported formats/features. All phased and unresolved requirements remain in the product backlog; any change requires user approval.

| ID | Class | Phase | Requirement |
|---|---|---|---|
| FR-001 | M | R2 | DOCX editor: create/open/edit/save; text, paragraphs, styles, lists, tables, images, page layout, headers/footers and find/replace. |
| FR-002 | M | R3 | XLSX editor: cell/row/column CRUD, formatting, formulas, references, recalculation, worksheets, filters, sorting, charts and freeze panes. Document formula support and errors. |
| FR-003 | M | R4 | PPTX editor: create/edit/reorder/delete slides, text, images, shapes, themes/layouts and slideshow preview. |
| FR-004 | M | R1 | PDF read, search when text exists, create, annotate, merge/split, rotate/reorder/delete pages. Preserve original on failed operation. |
| FR-005 | M | R1 | CSV create/open/edit/save, row/column CRUD, filtering/sorting, delimiter and encoding handling, quoted fields. |
| FR-006 | M | R1 | Unified workspace: browse authorized locations, recent files, favorites, search, create/rename/copy/move/delete/share, metadata, confirmation and safe conflict handling. |
| FR-007 | P | R5 | Local conversion of declared Office formats to PDF and spreadsheet to CSV, with explicit loss warnings; other conversions only where validated. |
| FR-008 | M | R1+ | Undo/redo for declared edit operations, autosave checkpoints, recovery and safe save for each released editor. |
| FR-009 | M | R1+ | iOS-inspired light/dark/system themes, consistent navigation and adaptive layouts. |
| FR-010 | M | R1+ | On-device processing; no INTERNET permission in merged release manifest, network dependency, mandatory login, telemetry or ads. |
| FR-011 | P | R5 | Camera scan, crop, rotate, multi-page PDF; optional camera permission only when needed. |
| FR-012 | P | R5 | Bundled offline OCR; extract/copy/export text and searchable PDF where validated. English is the approved initial language; other languages require planning. |
| FR-013 | P | R5 | Optional biometric/device-credential app lock and protected document handling where supported; never represent app lock as file encryption. |
| FR-014 | P | R5 | Android print/share via explicit user action; no in-app networking, document exposure or silent uploads. External print/share targets may communicate independently; disclose this and do not require them for offline core operations. |
| FR-015 | U | R0/R6 | Native DOC/XLS/PPT create/edit/save in original format (not conversion-only). Verify engine support and round-trip fidelity. Any fallback or scope reduction needs approval. |
| FR-016 | U | R0/R6 | Full PDF content editing including existing text/images, object placement and save; assess fonts, layout, scanned pages, protected/signed PDFs. Distinguish OCR overlays and annotations from real edits. |
| FR-017 | M | R1 | TXT create/open/edit/save with declared encoding support, preservation of line breaks and warnings on lossy conversion. |
| FR-018 | P/U | R0/R6 | ODT/ODS/ODP create/view/edit/save as proposed in original discovery; evaluate engine feasibility; include in the approved roadmap, subject to technical feasibility. |

## Non-functional and engineering requirements
| ID | Requirement |
|---|---|
| NFR-001 | All released core functions work in airplane mode after installation, including OCR without model downloads. No network required for launch, editing, or saving. |
| NFR-002 | No ads, analytics, remote processing, telemetry, account requirement or unauthorized data egress. Verify release manifest and dependency behavior. |
| NFR-003 | Safe saves preserve last valid original on failure. Prefer verified temp output plus atomic replace where supported; otherwise safe backup/save-as with clear error. |
| NFR-004 | Proposed cold-start p95 <= 3 seconds on agreed reference device and fixed workload; P02/P07 record device, method and sample size (proposed 20 runs). Additional editing latency, memory and file-size budgets established during P02. |
| NFR-005 | Android 10+; test minimum supported OS and current target OS, phones/tablets, orientations. P02 determines compile/target SDK and supported ABIs. |
| NFR-006 | Adaptive phone and tablet layout, portrait/landscape, light/dark/system preference. |
| NFR-007 | TalkBack labels/focus, scalable text, contrast and accessible controls; test representative workflows. |
| NFR-008 | Modular, maintainable, testable architecture; format adapters and clear contracts; no simulated editor functions in release. |
| NFR-009 | Validate malformed, oversized, hostile, encrypted and unsupported files; bounded resource use; sandbox parsing where feasible; no macro/script execution by default; no arbitrary external-link fetching. |
| NFR-010 | Recover changes up to last valid autosave checkpoint after process termination; proposed interval <=30 seconds when actively editing, subject to P02 measurement. |
| NFR-011 | License-compatible dependencies; SBOM, notices, source obligations, redistribution review. No paid SDK or service without explicit approval. |
| NFR-012 | Least privilege and user-selected file/directory access; no broad storage permissions by default, no access outside grants. |
| NFR-013 | Document fidelity: preserve unedited supported structures, formulas, layout, styles and media within format-specific validated scope. Never silently discard unsupported features; warn, block overwrite or offer save-as. |
| NFR-014 | GitHub Actions reproducible documented builds with pinned toolchain/dependencies, tests, APK and AAB artifacts, hashes and signing separation. Byte-identical unsigned builds to be assessed; signed release keys protected, no secrets committed. |
| NFR-015 | Release gate: no open P0/P1 release-blocking defects, no known critical security/data-loss defects; supported features verified, actual evidence and limitations published. |

## Business rules and user journeys
- BR-001: Default to local user-controlled files; ask consent before overwrite, irreversible deletion, sharing or external app handoff. Handle revoked permissions and unavailable providers gracefully.
- BR-002: Do not execute embedded macros, scripts or remote links. Preserve unsupported content where safe and documented; reject unsafe inputs.
- BR-003: Opening a file does not modify it. Lossy conversion is explicit, preferably creates a new file, and never silently overwrites source.
- BR-004: Unsupported/encrypted/protected/signed features require truthful status and safe fallback. Warn before invalidating signatures. No bypass of document protection.
- BR-005: No public release claim or Play Store publication without authorization; private debug builds clearly labeled.
- Journey J01: select or create document -> format editor -> edit/undo -> validate/save -> independently reopen.
- Journey J02: select spreadsheet -> change inputs/formulas -> recalculate -> save/reopen -> verify values and layout.
- Journey J03: select PDF -> annotate/page operations or supported true content editing -> save-as -> inspect output.
- Journey J04: scan -> crop/rotate -> local OCR -> review -> save searchable PDF/text where supported.
- Journey J05: process terminated mid-edit/save -> recover last checkpoint -> verify source remains valid.
- Journey J06: browse/search -> rename/copy/move/delete with consent -> permission revoked -> controlled error.
- Journey J07: select supported conversion -> see fidelity warning -> create output -> print/share only by explicit handoff.

## Proposed phased release boundaries
R0: architecture proofs of concept (not public product release); evaluate engine embedding, offline operation, license, editing fidelity, performance, packaging and threat model. R1: shell, file manager, TXT/CSV, basic PDF tools, recovery, themes. R2: DOCX vertical slice. R3: XLSX vertical slice. R4: PPTX vertical slice. R5: scanning, OCR, conversions, print/share, app lock and hardening. R6: legacy formats, full PDF content editing, OpenDocument support and full compatibility qualification; feasibility work starts in R0 and delivery may be brought forward if validated. Each release is subject to independently passing applicable acceptance tests. R1 is not the complete Office suite; public first release scope and release authorization remain user decisions.

## Explicit out of scope unless approved
Cloud storage/sync, collaboration, online accounts, remote AI, ads/analytics, server conversion, paid dependencies, iOS/desktop applications, macro execution, guaranteed editing of every possible Office/PDF feature, bypassing document security, automatic Play Store submission. No promise of universal pixel-perfect fidelity; define supported feature matrix and corpus with P02.

## Unresolved / architecture gates
U01 engine integration and redistribution license (including Android offline embedding, native ABI/packaging and source obligations); U02 native legacy write and round-trip; U03 true PDF text/image editing and scanned/protected/signed cases; U04 format fidelity corpus and feature limits; U05 device/size/performance budgets; U06 OCR language/model packaging and accuracy; U07 Android target SDK, ABI and release signing custody; U08 ODF technical capability and fidelity validation; U09 provider save atomicity, backup/recovery policy; U10 whether public release begins at R1 or after core Office editors. None authorizes scope reduction. P02 must report actual experiments, failures, costs and tradeoffs; obtain approval for material exceptions.

## Success metrics (proposed)
100% applicable mandatory acceptance tests pass at each release; zero INTERNET permission in merged manifest; zero known release-blocking/security/data-loss defects; 100% supported corpus files reopen in independent compatible readers without repair warnings; p95 cold start target as above; documented fidelity comparison, actual test devices and build provenance. No measured results exist yet.

See REQUIREMENTS_TRACEABILITY.md for test definitions. Stakeholder approval is recorded in DECISIONS.md; independent review and canonical merge are pending. No implementation or test result claimed.
