=========
Changelog
=========


0.4.0 (2026-12-08)
------------------

- **changed**: Migrated all 3 editions (``strena_sexangula``, ``mysterium_cosmographicum``, ``harmonices_mundi``) to 100% resource-root assembly from ``resources/<edition>/{structure_map.json,en,summary,notes,apparatus}``, exporting all 61 chapter ``:subtitle:`` fields out of Python into JSON and eliminating in-place ``docsrc/`` reads in ``assemble.py``.
- **fixed**: Restored Latin/English structural, heading, and diagram parity across all 3 editions (including ``.. enunciation::`` blank-line formatting on ``harmonices_mundi`` folios and ``archival-plate`` class deduplication) and removed reading-track ``fol. 0xxx`` leaks.
- **verified**: Added empty-``docsrc`` assembly test in ``tests/test_assemble.py`` (**24/24 tests pass**), zero-diff ``publish assemble --check``, and zero-warning clean Sphinx HTML builds.

0.3.5 (2026-12-06)
------------------

- **Primary-Source Title, Track-Language & Structural Parity Across All 4 Books (138 Units)**: Verified headings directly against 1596 (*Mysterium Cosmographicum*), 1611 (*Strena Sexangula*), and 1619 (*Harmonices Mundi*) archival scans, stripping invented topical glosses from the 64 unheaded Books I–II units and *Strena* Parts I–IV, restoring full verbatim 1596/1619 Latin chapter rubrics (including fixing misattributed Book III Cap. XVI back to *Quid sit Cantus per Harmoniam, seu figuratus* and restoring dropped 1596 *Mysterium* clauses), and removing editorial year/``Finis``/gloss tags from ``epistola_1597`` and all title pages.
- **Provenance Colophons & Dry-Run Parity**: Migrated ``geometor.kepler.assemble`` to compact ``.. container:: provenance-colophon`` via ``render_provenance_colophon``, added ``diffs`` dry-run verification in ``assemble_edition(..., write=False)``, preserved clean ``docsrc/sources/`` without legacy ``_stats.rst.inc`` files, and added full title-parity regression tests in ``tests/test_assemble.py``.

0.3.4 (2026-12-03)
------------------

- **Right Margin Rail Marginalia Pilot (``publish v0.13.0``)**: Migrated all **108** Latin printed marginalia across *Harmonices Mundi* Book IV, Cap. VII folios (``resources/harmonices_mundi/folios/0247.rst``–``0265.rst``) and all **102** English inline ``*[In the margin: ...]*`` glosses in ``docsrc/harmonices_mundi/liber_iv/cap_07/index.rst`` to native ``:margin:`` sidenotes floating beside their anchor lines (preserving all ``*Nota diplomatica*`` textual notes as footnotes), reassembled ``cap_07/la.rst`` deterministically from source, and verified zero ``publish audit-book --strict`` issues and zero Sphinx build warnings.

0.3.3 (2026-12-01)
------------------

- **Declarative Collection Container Assembly**: Wired all 8 Book Codex ``.. collection::`` container pages into ``structure_map.json["collections"]`` so ``publish assemble`` deterministically builds every book/chapter container and live ``docsrc/sources/_stats.rst.inc`` coverage stats from source (0 diffs under ``--check``).

0.3.2 (2026-12-01)
------------------

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.3.1 (2026-11-30)
------------------

* **changed**:

  * **Curated Inverted Renaissance Art Plates & Zero Sketch SVGs (``publish v0.9.0``)**: Retained and inverted all **31** curated Renaissance archival plates, engravings, woodcuts, and movable-type musical scores across *Mysterium Cosmographicum* (7), *Strena Sexangula* (2), and *Harmonices Mundi* (22) to crisp white-on-black dark-theme plates (``:class: archival-plate``), promoted all **14** routine 2D geometric diagrams to vector-only ``.euclid-graphic`` SVGs in ``docsrc/`` (preserving all 45 original crops in ``resources/``), updated all three book hero cards to ``:media_style: dark-plate``, purged all **22** legacy Hough-line bitmap-trace sketch SVGs, replaced ``0074.g1.svg`` (Five Platonic Solids) and ``0085.g1.svg`` (Rhombic Dodecahedron & Triacontahedron) with genuine 3D projections rendered via ``geometor.polyhedra``, and replaced ``0239.g1.svg`` with an exact 2D mathematical star-polygon construction.
  * **Footer Navigation Bar Folio Links & Unbroken Prose (``publish v0.10.0``)**: Removed all inline ``.. folio::`` directives across all 137 compiled units (``index.rst`` + ``la.rst``) and Latin title pages, restoring unbroken cross-folio prose and moving all source folio links into ``:folios:`` frontmatter rendered inside the Book Codex bottom navigation bar.

0.3.0 (2026-11-29)
------------------

* **added**:

  * **Auditable 442-Folio Vision Pipeline & ``src/`` Assembler (``geometor.kepler.assemble``)**: Visually transcribed and audited **100% of all 442 content folios** across all 616 tracked *editio princeps* 300-DPI scans — *Strena seu de Nive Sexangula* (1611: 23/23 content folios, 64 scans), *Mysterium Cosmographicum* (1596: 90/90 content folios, 194 scans), and *Harmonices Mundi Libri V* (1619: 329/329 content folios, 358 scans) — into ``resources/<edition>/folios/<NNNN>.{rst,notes.rst,json}``, ``structure_map.json``, and ``resources/folio_reviews.json``, deterministically compiled into **137** multi-track Book Codex units with zero split words across ``.. folio::`` milestones and auto-generated GitHub PR provenance tables in every ``notes.rst``.
  * **Primary-Source Recoveries**: Recovered the 1596 *Mysterium* Title Page, *Lector Amice Salve*, 5-page *Epistola Dedicatoria* (``mysterium_cosmographicum/dedicatoria/``), full Graz *Praefatio*, and complete *Caput XV* orbital table; recovered **31 previously missing canonical units** in *Harmonices Mundi* including King James I ``dedicatio``, 23 Book I definitions/propositions through ``comparatio_50`` (*FINIS Libri I.*), Book II ``consectarium_29``–``consectarium_30`` (*FINIS LIBRI II.*), extended Books III–IV ``cap_01`` (Proclus), and Book V ``prooemium``, ``cap_01``, ``cap_02``, ``cap_10`` (*Epilogus de Sole* & Proclus's Greek Hymn to the Sun), and ``appendix`` (Ptolemy Book III, Robert Fludd, and p. 255 *Emendanda*).
  * **Universal Summaries & Studies Separation**: Added ``summary.rst`` at every container and unit node across all treatises, moved interactive 3D CAD and Web Audio studios into ``docsrc/studies/``, relocated modern explanatory ``fig0*`` schematics into sibling ``summary.rst`` files, and elevated ``epistola_1597`` to top level.
  * **Expanded Verification Suite (``tests/test_assemble.py``)**: Full regression tests covering structure audits, dry-run assembly, cross-folio word healing, split-folio graphic routing, and 1619/1596/1611 textual recoveries across all three treatises (**21/21** pytest passed, ``publish audit-book --strict`` **0 issues / 0 advisories**, ``publish build --clean`` **0 warnings**).

* **removed**:

  * Purged 552 stale raw OCR/dump text files from ``resources/`` in favor of visually verified per-folio ``.rst`` and ``.notes.rst`` witnesses.

0.2.1 (2026-11-29)
------------------

- Removed legacy ``mathjax3_config`` override from ``docsrc/conf.py`` to inherit ``photon-platform/publish`` ``v0.6.0`` MathJax v4 click-to-zoom and unified ``GeometorStage`` assets; refreshed social banners and rebuilt documentation.

0.2.0 (2026-11-19)
------------------

* **added**:

  * **Exact Symbolic Celestial Music Engine (``geometor.kepler.music``)** & **Live Web Audio Studio (``docsrc/_static/harmonices-mundi-studio.html``)**: 100% exact ``sp.Rational`` 5-limit Just-Intonation transcription of Kepler's 1619 *Harmonices Mundi* folios ``0297``–``0302`` and 1596 Monochord (folio ``0050``), featuring all **7 voices** on folio ``0299`` (Saturn, Jupiter, Mars, Earth *MI–FA–MI*, Venus, Mercury's 14-note arpeggio, and the Moon's marginal cradle monody), all **4 Universal Six-Planet Creation Chords** (folios ``0301``–``0302``), live elliptical Keplerian Orbital Orrery Choir with golden Consonance Beam Detector, interactive vibrating brass Monochord & constructible-polygon plucker, pre-rendered stereo Cathedral Organ ``.mp3`` recordings, and a microtonal 14-bit pitch-bend ``.mid`` score.
  * **Tabula III (Folio 0034) 13-Group Parametric 3D CAD Model (``tabula_iii_3d/``)** & **WebGL PBR CAD Studio (``docsrc/_static/tabula-iii-3d.html``)**: Full architectural reconstruction of Christoph Leibfried's 1597 folding copperplate obeying Kepler's exact Caput XIII insphere/circumsphere ratios ($1/\sqrt{3}$, $1/3$, $\sqrt{(5+2\sqrt{5})/15}$)—six thick-walled cutaway planetary bowls ($\alpha$–$\lambda$), five mitered open-frame Platonic scaffolds ($\beta$–$\kappa$), Solar core ($\mu$), and carved 1597 pedestal—exported to IngeTrazo ``.igz``, Binary glTF ``.glb``, Wavefront ``.obj``/``.mtl``, and native Blender ``.blend`` with studio renders, paired with interactive 3D Kepler–Poinsot Star Polyhedra in Book II, Prop. XXVI.
  * **Complete 616-Folio Primary-Source Provenance & Paired Archival Plates**: Ingested 300-DPI scans across *Mysterium Cosmographicum* (1596, 194 folios, complete Chapters I–XXIII), *Strena Sexangula* (1611, 64 folios), and *Harmonices Mundi* (1619, 358 folios), extracting **34** contrast-normalized archival bitmap plates (including Universal Chords ``0301.g1.png`` & ``0302.g1.png``) paired with **14** calibrated five-layer ``.euclid-graphic`` SVG vectorizations (**61/61** ``.. folio::`` directives and **164/164** ``:folio:`` badges resolved; zero orphans).
  * **Illustrated Visual & Symbolic Audit Log (``docsrc/log/26.323-155100/``)**: Preserves headless Chromium WebGL/Canvas audit captures, multimodal scan findings, and the 4-gate verification matrix.

* **changed**:

  * Elevated all three treatises into canonical top-level English-first standalone Book Codices (``mysterium_cosmographicum/``, ``strena_sexangula/``, ``harmonices_mundi/``) with one chapter or proposition per page, synchronized four-track navigation (``English · Latin · Summary · Notes``), native Latin companion title pages (``title-la.rst``), and structured ``People`` and ``Sources`` directories.

0.1.4 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.3 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.2 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.1 (2026-11-14)
------------------

- Standardized Book Title Page, top-level header navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author and Translator profiles in People, and English structural terminology.

0.1.0 (2026-11-12)
------------------

* **Exact Symbolic ``geometor.kepler`` Engine**:

  * ``mysterium_spheres``: Exact 3D vertex derivations of all five Platonic insphere/circumsphere ratios and quadrances over $\mathbb{Q}(\phi)$, polar-duality equality proofs, six-planet nested Copernican radii from *Terra* ($R = 1$), and ``@proposition("Mysterium.Praefatio.Graz1595")`` straightedge-and-compass planar nesting in ``geometor.model``.
  * ``strena_packing``: Exact 3D geometric analyzers for the 14-vertex Rhombic Dodecahedron ($\sqrt{2}:1$, dihedral $120^\circ$, space-filling) and 32-vertex Golden Rhombic Triacontahedron ($\phi:1$, dihedral $144^\circ$), exact FCC/HCP close-packing density $\frac{\pi}{3\sqrt{2}}$ vs. simple cubic $\frac{\pi}{6}$, ``@proposition("Strena.HexagonalRosette")`` 7-circle close-packing rosette, and Fibonacci/Cassini identity verifier.
  * ``harmonices_geometry``: ``@proposition("Epistola.1597.KeplerTriangle")`` pure ruler-and-compass construction of the Kepler Right Triangle $(1, \sqrt{\phi}, \phi)$ over ``get_kepler_field()``, Mästlin's ``0.6180340`` decimal check, cyclotomic minimal-polynomial constructibility classifier ($n = 3 \dots 16$) & Proposition XLV heptagon cubic ($x^3 + x^2 - 2x - 1 = 0$) + Bürgi chord sextic ($y^6 - 7y^4 + 14y^2 - 7 = 0$), exact derivation of all **11 uniform Archimedean planar tilings**, ``Figure Aa`` star-pentagram angle verifier, and Book V **Third Law** $(T_1/T_2)^2 = (a_1/a_2)^3$ + six-planet harmonic consonances.

* **Five-Unit Four-Track Bilingual Book Codex (``docsrc/cosmos_and_harmony/``)**:

  * Complete ``-en.rst``, ``-la.rst``, ``-summary.rst``, and ``-notes.rst`` tracks across Units I–V (*Mysterium Cosmographicum*, *Strena seu de Nive Sexangula*, *Harmonices Mundi* Books I, II, and V + 1597 Kepler Triangle letter).
  * **9** interactive ``.euclid-graphic`` SVG figures with ``data-ref`` ↔ ``:g:`` wiring generated by ``scripts/build_figures.py``.
  * Enriched critical apparatus registries (32 persons, 23 primary & modern citations, 20 Latin/mathematical glossary entries, and 10 cross-corpus GEOMETOR concordances).
