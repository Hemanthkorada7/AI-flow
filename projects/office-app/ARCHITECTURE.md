# PLAN-001 — architecture candidate v0.1 (DRAFT, not approved)
Project: office-app. Baseline: DISC-001 v1.0 on main 7b44f2d81b8457f9721b4a790dc1191fcb7144d1; completion PR #2 merged. This is an R0 candidate, not G2 approval. Do not import plan.json or activate implementation until PLAN-001 completed. Desktop spike results in SPIKE_RESULTS.md; Android SDK/emulator unavailable in this session.

## Proposed architecture
```mermaid
flowchart TD
  U[User] --> UI[Kotlin Compose adaptive UI]
  UI --> S[Document session and command coordinator]
  S --> W[Workspace and SAF broker]
  W --> F[User-granted local files]
  S --> J[Private working copies and recovery journal]
  J --> M[Room metadata]
  S --> E[Bounded local engine adapters]
  E --> O[LibreOffice-derived Office candidate]
  E --> P[PDFium PDF candidate]
  E --> T[TXT and CSV adapter]
  E --> C[Tesseract OCR candidate]
  E --> V[Validate output]
  V --> W
  UI --> H[Explicit Android print and share handoff]
```
Native Kotlin/Compose shell with isolated parser workers where feasible; one app and no remote services, no Internet permission. Evaluate embedded Office engine UI vs native canvas interface, including input, selection, IME, accessibility, zoom, undo and rendering. No TCP/loopback dependency permitted without demonstrated compatibility with strict offline/no INTERNET permission. No WebView remote fetch, remote fonts or model download. Prefer local file descriptor or bounded private working copy; test URI-backed sources, including remote-provider disclosure and refusal where appropriate. No server/database infrastructure; P04 owns local engine and persistence contracts.

## Options and decision candidates
A (preferred for spike): local LibreOffice-derived engine (Collabora mobile build as reference) + PDFium C API + Tesseract4Android + Compose. Broad Office format coverage suggested by desktop spike; risks native build/ABI/size, integration surface, complex fidelity, MPL/source notices and third-party license audit. LibreOffice Viewer editing is explicitly experimental; do not ship it as a production editor unchanged. Collabora mobile source is a reference, not a selected binary SDK. 
B: Kotlin/Java format-specific libraries (e.g., Apache POI for OOXML/OLE2) and custom editor/rendering. Apache-2.0 candidate; Android compatibility, layout fidelity, formula/rendering and legacy writers require large engineering effort; file APIs do not imply UI/editor parity.
C: commercial SDK: unapproved cost/license; reject for now unless user explicitly authorizes. Cloud service/server editing rejected by FR-010. No library selected or purchased.
PDFium supports page object primitives; paragraph reflow, font subset/encoding, clipping, nested form XObjects, complex scripts, signatures and encryption remain unproven. Prefer object-level edits with safe refusal on unsupported structure rather than overlay or destructive rewrite. Compare PDFBox-Android as secondary candidate for page/annotation operations only after license and capability review. Tesseract4Android Apache-2.0 candidate; verify Leptonica, traineddata redistribution and APK manifest. All dependency costs assumed zero acquisition only for open-source evaluation; build time, testing, maintenance, disclosure obligations and storage costs not measured.

## Modules and contracts
Proposed separate application repo (URL not yet approved/registered), Gradle multi-module: app, ui-design, core-model, core-storage, core-session, engine-api, engine-office, engine-pdf, engine-text, engine-ocr, feature-workspace, feature-editors, feature-scan, qa-fixtures. Control repo holds plan/evidence. Interface: probe(input) -> capability/error; open(sourceFd or workingCopy, limits) -> sessionId; snapshot(session, viewport) -> render and semantic state; apply(session, typed command, revision) -> new revision or conflict; checkpoint(session) -> verified private snapshot; export(session, originalFormat, destinationTemp) -> validation result/warnings; close(session). Capability flags are format/feature-specific; disable unsupported commands; no fake successes. Engine owns format semantics and undo; coordinator owns lifecycle, saves and revision checks. UI never writes source files directly. Use cancellable serialized mutation queue per session; bound background render/OCR and page tiles, no unbounded byte-array allocations.

Room/SQLite schema proposal: documents(id, uri, displayName, mime, lastSeen, favorite, providerFingerprint); sessions(id, documentId, revision, dirty, state, originalFingerprint, lastCheckpointId); checkpoints(id, sessionId, revision, privatePath, hash, createdAt); save_journal(id, sessionId, revision, tempPath, backupPath, targetUri, stage, expectedFingerprint); preferences(theme, appLock). No document body in metadata DB, no credentials or document content in logs. Encrypt sensitive private storage only with separately tested key/recovery design; app lock is not encryption. Local DB migrations and checkpoint retention limits required.

Save protocol: snapshot to private temp; fsync where supported; independent reopen/structural validation; check source fingerprint/conflicts; retain last valid backup; use atomic same-filesystem replace only if guaranteed; SAF provider without safe atomic replace defaults to save-as to a newly created document, verify then report success. Never truncate original on uncertain providers. Journal stages PREPARED/VERIFIED/PUBLISHED/CONFIRMED; reconcile after crash without blindly overwriting changed source. Explicit consent for destructive operations. Revoked grant stops operation. Recovery tests inject full disk/process death/provider failure. Internal files in app-private storage; disable cloud backup of work files, assess Android backup rules; no broad storage grant.

Threat model: malicious zip/XML/OLE/PDF, decompression bombs, font/image parsing, embedded macro/script/external refs, path traversal, URI spoofing, oversized/OOM, unauthorized export, backups/lock, compromised dependencies. Limit decompression depth/size and parser time/memory; deny external entities and active content; use least privilege, explicit exported-component allowlist, read-only input/isolated process if compatible, scoped FD handoff, no secrets in logs. Refuse encrypted/protected actions unless authorized; warn before signature invalidation; signed documents default save-as. Security review and fuzz corpus required.

## Provisional performance/device budgets (not measured, require G2)
API 29 min; proposed compile/target 36 (verify actual distribution requirements at release); arm64-v8a production candidate, x86_64 emulator for QA; 32-bit coverage decision after engine build. Reference low/mid phone with 4GB RAM and physical tablet plus API29 and API36 emulator/device. Cold start p95 <=3s (>=20 runs); interactive edit p95 <=100ms for small text/cell edit, render first page <=2s on small reference files; checkpoint <=30s active; initial test limits 25MB Office, 100MB PDF, 10MP scanned page, 250MB decompressed archive; target peak RSS <=400MB on reference workload; limits proposed not blanket support claims. Measure PSS/RSS, APK per-ABI size, battery, latency, memory/timeout, page/slide/cell complexity; calibrate before approval. OCR initial English bundled model, provisional clean print CER <=5% across >=30 labeled pages; report degraded scans separately. No network even on first run.

## R0 mandatory experiments / decision gates
U01: pinned source builds for Office/PDF/OCR on API29 & 36, physical arm64 and x86_64; license/source distribution notices, SBOM, no INTERNET manifest, airplane-mode all tested flows. U02: AC-024 all 3 original formats create/edit/save/reopen; complex corpus and independent readers. U03: AC-025 real PDF text/image replacement incl. fonts, clipping, nested objects and protections. U04/U08: stratified fixtures (simple + complex for each format, >=10 per format proposed), independent readers, formulas/visual diffs, unsupported feature warnings. U05: benchmarks above. U06: packaged OCR model/accuracy/size. U07: SDK/ABI and signing custody; no keys in Git. U09: SAF atomicity and fault injection. U10: Product Owner decides public first-release boundary; no automatic publication. If any essential test fails, propose alternatives and impacts; obtain explicit approval before changes. No engine acceptance based on desktop-only results.

## Release and testing
R0 spikes within PLAN-001, not implementation. R1 shell/TXT/CSV/basic PDF; R2 DOCX; R3 XLSX; R4 PPTX; R5 scan/OCR/conversion/lock/print/share; R6 legacy/PDF true edit/ODF qualification, earlier only if approved. plan.json provisional dependency graph; root depends PLAN-001; import only after G2 and reviewed PLAN-001 completion. Every phase independently tested and G4/G5 gated. Build inputs pin exact Gradle/AGP/JDK/NDK/SDK/native commits, verify checksums; CI lint/unit/instrumentation, APK/AAB, SBOM, license notices, signature verification, hash/provenance; signing separate with owner-controlled key; no release without approval. Rollback: retain previous compatible signed release and verified backups; migrate schema forward and test rollback limitations. Store sanitized actual test outputs and corpus manifest, not private user files.

## References
https://blog.documentfoundation.org/blog/2023/11/24/libreoffice-viewer-app-for-android/
https://github.com/CollaboraOnline/CollaboraOnline.github.io/blob/master/content/post/build-code-android.md
https://poi.apache.org/components/
https://pdfium.googlesource.com/pdfium/+/fbe978d91f39b39fd0e5b44b1aaedbe621a4c938/public/fpdf_edit.h
https://github.com/adaptech-cz/Tesseract4Android
https://developer.android.com/training/data-storage/shared/documents-files
https://developer.android.com/google/play/requirements/target-sdk
