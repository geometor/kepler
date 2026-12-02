:navigation: header
:order: 11
:nav_title: Sources
:breadcrumb_title: Sources

.. _sources:

=======
Sources
=======

.. rubric:: Primary Witnesses, Semantic Assembly & Graphics Provenance

Every treatise in this collection is transcribed directly from Public Domain Neo-Latin *editiones principes* (Tübingen 1596, Frankfurt 1611, Linz 1619) and collated against Christian Frisch's critical *Opera Omnia* (1858–1868); no copyrighted modern English translations were consulted. Each book passes through a deterministic four-stage Digital Scriptorium pipeline:

1. **Archival Ingestion** — 300-DPI scans indexed in ``structure_map.json`` separating frontmatter, body folios, bound-with treatises, and blank leaves.
2. **Multimodal Vision Transcription** — Page-by-page diplomatic transcription (``<NNNN>.rst``) and philological notes (``<NNNN>.notes.rst``) inspected directly from scans rather than OCR.
3. **Graphics Calibration** — Routine geometric diagrams reconstructed as interactive ``.euclid-graphic`` SVGs wired with ``:g:``/``:eq:`` bindings; genuine Renaissance engravings preserved as dark-mode inverted plates.
4. **Deterministic Assembly** — ``publish assemble`` heals split hyphenations across page turns, compiles four synchronized tracks (*English · Latin · Summary · Notes*), attaches bottom-bar folio links, and injects GitHub audit tables into every ``notes.rst`` page.

.. include:: _stats.rst.inc

Canonical IDs & Traceability
----------------------------

* **Treatise Units** — ``Dedicatoria``, ``Praefatio``, ``Cap. I``–``Cap. XXIII`` (*Mysterium*); ``Epistola 1597`` (*Letter to Mästlin*); ``§ 1``–``§ 4`` (*Strena*); ``I.Def. I``–``V.Cap. IX`` (*Harmonices*).
* **Folio Provenance** — Frontmatter ``:folios:`` powers the bottom-bar scan links on every reading page and the per-folio GitHub traceability table on its ``notes.rst`` companion.
* **Semantic Apparatus** — Works cited inside Kepler's treatises live in :doc:`Bibliography </bibliography/index>`; cross-corpus mappings and post-Kepler mathematics live in :doc:`Concordance </concordance/index>`.

Source Dossiers by Book
-----------------------

Each book has its own source dossier detailing its archival witness, graphics pipeline, specimen pages, and primary-edition records:

.. source-directory::
   :sort: year
