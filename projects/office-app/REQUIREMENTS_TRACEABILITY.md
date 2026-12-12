# Requirements traceability matrix — stakeholder-approved v1.0; independent review pending
All tests are NOT RUN. IDs AC-001–015 preserve the discovery intent; later IDs expand coverage. P02 must define fixtures, reference devices and format-specific limits; P07 executes and reports actual outcomes. Gated capability tests are required before claiming that capability, not waived by phasing.

| Test | Requirement IDs | Acceptance condition | Phase |
|---|---|---|---|
| AC-001 | FR-001,NFR-013 | Create/edit/save/reopen DOCX containing text/styles, images, tables, lists, headers/footers; confirm supported formatting. | R2 |
| AC-002 | FR-002,NFR-013 | Edit XLSX cells and references, recalculate known formula results, manipulate sheets/filters/charts, save/reopen. | R3 |
| AC-003 | FR-003,NFR-013 | Create PPTX, add/edit/reorder/delete slides, shapes/images, preview and reopen. | R4 |
| AC-004 | FR-004 | Create/read/search text PDF, annotate, merge/split, rotate/reorder/delete pages; verify count/order and output rendering. | R1 |
| AC-005 | FR-005 | Edit CSV with quoted delimiters, embedded newlines, Unicode and empty cells; preserve semantics after reopen. | R1 |
| AC-006 | FR-010,NFR-001,NFR-002 | Fresh installed release works in airplane mode for all released core features; inspect merged APK manifest for no INTERNET permission, dependencies for networking and logs for unauthorized egress. | All |
| AC-007 | FR-001,FR-002,FR-003,FR-015,FR-016,FR-018,NFR-013 | Round-trip declared corpus; independent editors open without repair; compare supported structures, formula results, rendering and media; warning/safe save-as for unsupported content. | Per format |
| AC-008 | FR-008,NFR-010 | Force-stop during editing, restore last valid checkpoint and verify original; measure checkpoint interval. | All editors |
| AC-009 | FR-009,NFR-006 | Switch light/dark/system themes and orientations on phone/tablet, ensure readable UI and preserved state. | All |
| AC-010 | FR-006,NFR-012 | Denied/revoked file grants prevent access outside authorized scope; permission requests are minimal. | All |
| AC-011 | FR-008,NFR-003 | Inject interrupted write, storage full and provider failure; original or last valid backup remains readable; clear error. | All editors |
| AC-012 | NFR-009 | Malformed, oversized, hostile and unsupported input yields controlled errors and bounded resource use; embedded macros/scripts do not run. | All |
| AC-013 | NFR-005,NFR-014 | Install signed APK on API 29 and agreed current target devices; critical workflow and upgrade preserve data; produce AAB and verify package signatures where applicable. | All |
| AC-014 | NFR-015 | QA review confirms no open P0/P1 release-blocking or critical security/data-loss defects; required tests pass. | All |
| AC-015 | NFR-004 | Measure proposed p95 cold start <=3s using agreed device, method and >=20 runs; report editing/memory budgets agreed in P02. | All |
| AC-016 | FR-006 | Create/rename/copy/move/delete/search/favorite files in authorized directories; conflict and cancellation handled; no unconfirmed destructive action. | R1 |
| AC-017 | FR-017 | Edit/save/reopen TXT with Unicode and line breaks, verify encoding handling. | R1 |
| AC-018 | FR-008 | Undo/redo declared operations and verify resulting saved document. | All editors |
| AC-019 | FR-007 | Convert representative supported Office files to PDF and spreadsheet to CSV offline; verify output, explicit loss warning and untouched source. | R5 |
| AC-020 | FR-011 | Scan multiple pages, crop/rotate/reorder and save valid PDF; denied camera permission handled. | R5 |
| AC-021 | FR-012,NFR-001 | Run bundled OCR in airplane mode; compare to agreed reference text, export/copy and searchable output where supported; report measured accuracy. | R5 |
| AC-022 | FR-013 | Optional app lock works and fails safely; protected files honor authorized access; no misleading encryption claim. | R5 |
| AC-023 | FR-014 | Print/share only after user action; cancel safely; no app network permission; external target behavior disclosed. | R5 |
| AC-024 | FR-015 | Create/open/modify/save DOC, XLS and PPT in their original formats independently; validate round-trip, not just conversion. | R0 feasibility / R6 release |
| AC-025 | FR-016 | Modify existing native PDF text and image objects, save, inspect independent renderer and object/text extraction; annotation/overlay alone fails true-edit test. Handle scanned/signed/protected cases honestly. | R0 feasibility / R6 release |
| AC-026 | FR-018 | Create/view/edit/save ODT, ODS, ODP and verify in independent editor. | R0 feasibility / R6 release |
| AC-027 | NFR-007 | TalkBack navigation, scalable text, focus and contrast checked across main user journeys. | All |
| AC-028 | NFR-008 | Review modular boundaries and tests; no placeholders for claimed production features. | All |
| AC-029 | NFR-011 | SBOM and license/redistribution obligations reviewed; no unapproved paid dependency. | R0 / all |
| AC-030 | NFR-014 | Clean CI runs using pinned build inputs generate verified APK/AAB and checksums; record provenance, signing and repeatability constraints. | All |

Business-rule coverage: BR-001 AC-010/016/023; BR-002 AC-012; BR-003 AC-007/011/019; BR-004 AC-012/022/025; BR-005 AC-013/014/030 and explicit release authorization. P01 acceptance: approved baseline, recorded approval, committed documentation, reviewed PR, handover. Product tests are not a prerequisite for discovery completion, but are required at their relevant release gates.
