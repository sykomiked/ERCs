# UNIFIED TREATY — BUILD PROGRESS TRACKER

**Goal:** Single official multilingual treaty document. Every section rendered inline in all
six AU languages (EN / FR / AR / PT / ES / SW). Nested master index. Treaty-format context
bridges between every section. JDR.png flag with symbolism. ASCW fonts only. Condensed
book-style formatting, < 800 pages, < 20 MB, watermarked (ASCW seal) on every page.

## HARD RULES
- **Languages inline:** EN, FR, AR, PT, ES, SW — each section repeated in all six, back-to-back.
- **Fonts:** ASCW fonts ONLY.
  - Latin (EN/FR/PT/ES/SW): `ASCW-Text-Regular/Bold/Italic.ttf`
  - Arabic (AR): `ASCW-Naskh-Regular/Bold.ttf`
  - African display/scripts as needed: Ethiopic, Tifinagh, Adlam, NKo, Vai, Osmanya
- **Flag:** `/Users/36n9/Downloads/JDR.png` — include as flag of ASCW & the Sicilian Crown,
  with symbolism of liberation and freedom.
- **Seal / watermark:** `/Users/36n9/Downloads/ascwseal.png` on every page.

## BOOK IDENTITY & FORMALITIES (added)
- **Title it as a book** with an applicable formal treaty name.
- **ISBN:** 979-8-90390-888-2 (on the imprint/colophon page).
- **No copyright notice.** Use **sovereign language**: this is the agreement and the public
  notification of the agreement (declaratory / notice-of-instrument language).
- Full official treaty formalities: title page, imprint/colophon, instrument identifier,
  preamble, articles, testimonium, signature & seal blocks, deposit clause.

## PRODUCTION QUALITY (added)
- **Hard cap: < 800 total pages** (compact book formatting; legible).
- **High quality:** all raster images/diagrams at **300–600 DPI**, **full color**.
- **Diagrams:** include all diagrams; highest quality; use 3D/isometric vector where possible
  (TikZ) so they stay crisp at any DPI.
- **Format mixing:** use **tabloid (11x17) landscape foldout pages** where appropriate
  (large maps, architecture diagrams, the Heat-Off diagram, org charts); A4 elsewhere.
- **Banking-grade security features** on formal pages: guilloché rosettes/borders,
  microprint lines, intaglio-style engraving look, serial numbers, void pantograph feel,
  seal registration marks, latent-image motifs — rendered in TikZ/vector, full color.

## SIGNATURE & SEAL PAGES (added)
- At the very end: **signature + stamp/consular-seal pages for every nation on Earth**,
  including microstates. Fresh blocks (no pre-filled signatures). Space for consular seal +
  apostille + signature + date per state. This is expected to consume a large page budget.

## CONTENT FILTERS (EXCLUDE / REPLACE)
- EXCLUDE entirely: genetic transformation, OHAD, Homo Draconis, Alpha Dracon.
- EXCLUDE entirely: personal blockchain/crypto projects; "the coin"; Dr. Brian Fontenot
  (must not appear at all).
- REPLACE: every "Ledgeral" reference → "GridChain" system (the technical implementation).
- EXCLUDE controversial / racy / off-topic intelligence.
- INCLUDE academic papers / journal articles WITH technology-transfer context bridges.

## ACOTO HANDLING (UPDATED)
- Do NOT concatenate `ACOTO_TREATY_MULTILINGUAL _3_ _1_.pdf` as-is anymore.
- Instead: rebuild ACOTO fresh from its original markdown WITHOUT signatures, in the same
  inline-multilingual format as the rest. User will sign again.
- Source markdown: `/Users/36n9/CascadeProjects/ACOTO_TREATY_AND_CHARTER.md` (EN charter,
  792 lines) and `/Users/36n9/CascadeProjects/ACOTO_TREATY_MULTILINGUAL.md` (2685 lines).

## DIRECTORY LAYOUT
- `UNIFIED_TREATY/progress.md`     — this tracker
- `UNIFIED_TREATY/sections/`       — one markdown file per document, 6-language inline
- `UNIFIED_TREATY/build_treaty.py` — render pipeline (ASCW fonts, watermark, condensed)
- `UNIFIED_TREATY/manifest.json`   — ordered list of sections + category + status

## TRANSLATION STATUS LEGEND
`[ ]` not started · `[~]` in progress · `[x]` complete (all 6 languages)

## FOUNDATIONAL DOCUMENTS (Part I)
- [ ] 00 — Front matter: title page, flag + symbolism, how-to-read (6 lang)
- [ ] 01 — ACOTO Founding Treaty & Charter (rebuilt, no signatures, Ledgeral→GridChain)
- [ ] 02 — Diplomatic Proposal Memorandum (MHFT)
- [ ] 03 — Treaty Addendum No. 1 (has FR/AR/PT/ES/SW already — verify/adopt)
- [ ] 04 — Trust Instrument (EN only — needs FR/AR/PT/ES/SW)
- [ ] 05 — Notarization Guide (has FR/AR/PT/ES/SW already — verify/adopt)

## SOVEREIGNTY FRAMEWORKS (Part II)
- [ ] ASCW Sovereign Bridge Framework
- [ ] Maritime / Admiralty Sovereignty Framework
- [ ] Sovereign Exchange Architecture

## INTELLIGENCE ASSESSMENTS (Part III) — curated, non-controversial
- [ ] (to be enumerated from manifest)

## OPERATIONAL FRAMEWORKS (Part IV)
- [ ] Agenda 2063 acceleration / 2033 roadmap
- [ ] PLAN 2372-T (curated)

## ECONOMIC INSTRUMENTS (Part V)
- [ ] Pan-African Prosperity & Protection Pledge
- [ ] Pay-It-Forward Protocol
- [ ] African Monetary Independence Doctrine

## ACADEMIC / TECHNICAL PAPERS (Part VI) — with tech-transfer context
- [ ] Harmonic-Subband OFDM Broadcast Modem
- [ ] 168-bit LCM Superframe transcoding
- [ ] Contraction-Mapping Audit Framework
- [ ] AIPI content-addressed capability protocol
- [ ] GridChain object-as-ledger architecture (technical, de-branded from Ledgeral)

## COUNTRY SIGNATURE PAGES (Part VII)
- [ ] All countries + micronations, fresh signature blocks

## NEXT ACTION
Begin 01 — translate ACOTO Charter fully into all six languages, inline, applying content
filters. Then wire the render pipeline.
