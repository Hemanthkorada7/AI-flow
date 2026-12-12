# PLAN-001 R0 initial spike evidence (desktop only)
Execution environment: Linux host; LibreOffice 25.2.3.2 (UNO system Python), pypdfium2 5.8.0 / PDFium 149.0.7825.0, Tesseract 5.5.0 / Leptonica 1.84.1, PIL, ReportLab and PyMuPDF used as test tooling. java/javac available; gradle, adb, sdkmanager not found on PATH; Android SDK/emulator not available. No APK, Android manifest, on-device runtime, external fidelity corpus, license review or benchmark performed.
Commands executed: /usr/bin/python3 /mnt/data/plan001-spike/office_spike.py ; python /mnt/data/plan001-spike/pdf_ocr_spike.py. Scripts generated synthetic files; Office UNO used a private temporary profile and local pipe, no service dependency for this host test. Original-format save via store() after reopening. Results:
```
doc: PASS original-format create/open/modify/store/reopen; 'original' -> 'edited'
xls: PASS original-format create/open/modify/store/reopen; '6' -> '14'
ppt: PASS original-format create/open/modify/store/reopen; 'original' -> 'edited'
docx: PASS original-format create/open/modify/store/reopen; 'original' -> 'edited'
xlsx: PASS original-format create/open/modify/store/reopen; '6' -> '14'
pptx: PASS original-format create/open/modify/store/reopen; 'original' -> 'edited'
odt: PASS original-format create/open/modify/store/reopen; 'original' -> 'edited'
ods: PASS original-format create/open/modify/store/reopen; '6' -> '14'
odp: PASS original-format create/open/modify/store/reopen; 'original' -> 'edited'
Original independent render/text verified
PDF: PASS existing text replaced and original image changed; independent extraction/render verifies 'EDITED' (0, 0, 255)
OCR: PASS one synthetic English line exact: OFFLINE OFFICE DOCUMENT 12345
```
Office reread used the same engine; not independent-reader fidelity proof. Presentation test replaced a simple text shape, not complex slide fidelity. PDF created one text and one image object using ReportLab; enumerated objects, called FPDFText_SetText and FPDFImageObj_SetBitmap, regenerated page content and saved; PyMuPDF verified original string absent, new text present, one image, and blue pixel (old red). No reflow, complex fonts or protected document tests. Tesseract synthetic clear line only; no camera or Android bundled model tests. No network isolation proof. AC-001–030 remain NOT RUN as product acceptance tests. Reproduction steps: on Linux with LibreOffice UNO, create native formats with the filters MS Word 97, MS Excel 97, MS PowerPoint 97, Office Open XML Text, Calc MS Excel 2007 XML, Impress MS PowerPoint 2007 XML, writer8, calc8, impress8. Save, reopen, change text/shape or A1=3 to 7 with B1=A1*2, store and reopen. PDF fixture 300x300 with ORIGINAL at (30,250), red 40x40 image displayed at (30,100) size 100; change text to EDITED and replace image with blue bitmap; assert independent extraction and rendered pixel at (60,150). OCR 1200x150 white image, 48px DejaVuSans black text at (30,30); tesseract input stdout -l eng --psm 7; compare exact expected. These steps describe the executed experiments; full original scripts are retained in session artifacts, not committed in this draft. Reproduce and expand in authorized Android R0 environment.
