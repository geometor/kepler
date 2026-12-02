:type: source_record
:author: Johannes Kepler
:year: 1596
:year_label: 1596 / 1621
:languages: Latin, English
:card_image: mysterium_cosmographicum/cap_02/0034.g1.png
:media_style: dark-plate
:description: 194 archival folios from the 1596 Tübingen quarto (collated with the 1621 Notae Authoris), 11 calibrated SVGs, inverted Tabula III copperplate, and 3D CAD studio.

.. _sources-mysterium-cosmographicum:

==========================================
The Cosmographic Mystery — Sources & Build
==========================================

.. rubric:: *Mysterium Cosmographicum* (Tübingen 1596; Frankfurt 1621) & *Epistola 1597*

The Journey
-----------

The primary witness is Georg Gruppenbach's 1596 Tübingen quarto comprising **194 scanned folios**: 7 frontmatter leaves, 83 body pages covering Kepler's Dedication, Preface, and Chapters I–XXIII, 94 bound-with leaves containing Georg Joachim Rheticus's *Narratio Prima* and Michael Mästlin's appendix, and 10 archive/blank leaves. Textual readings are collated against Kepler's annotated second edition (Frankfurt, 1621) and Christian Frisch's *Opera Omnia* Vol. I (1858), which also supplies the October 1597 :doc:`Letter to Mästlin </epistola_1597/index>` (p. 377).

Semantic Assembly & Graphics
----------------------------

* **Four-Track Assembly** — Vision-transcribed folio files (``resources/mysterium_cosmographicum/folios/``) compile deterministically via ``publish assemble`` into 25 units across *English · Latin · Summary · Notes*, healing cross-page hyphenation while retaining folio provenance in bottom-bar links and ``notes.rst`` audit tables.
* **Calibrated Vectors & Plates** — 11 geometric constructions are redrawn as interactive ``.euclid-graphic`` SVGs linked to prose via 293 ``:g:``/``:eq:`` bindings; 7 Renaissance woodcuts and folding copperplates—led by Christoph Leibfried's *Tabula III* (fol. ``0034``)—are preserved as dark-mode inverted plates.
* **3D Polyhedral Reconstruction** — The nested Platonic solids and six hemispherical planetary bowls are modeled parametrically in the :ref:`Tabula III 3D Studio <mysterium-3d-studio>`.

.. include:: _stats.rst.inc

Canonical IDs & Specimen Pages
------------------------------

Canonical identifiers follow Kepler's 1596 chapter structure: ``Dedicatoria``, ``Praefatio``, ``Cap. I``–``Cap. XXIII``, plus ``Epistola 1597``.

* :doc:`Cap. I — Copernican Geometry </mysterium_cosmographicum/cap_01/index>` — Calibrated ``.euclid-graphic`` vector figures with interactive ``:g:`` hover highlights.
* :doc:`Cap. II — Primary Demonstration & Tabula III </mysterium_cosmographicum/cap_02/index>` — Inverted 1596 folding copperplate paired with the interactive 3D cutaway model.
* :doc:`Cap. XIII — Folio Audit Trail </mysterium_cosmographicum/cap_13/notes>` — GitHub provenance table linking scans, transcriptions, and philological notes for the insphere/circumsphere ratios.

Primary Witnesses & Critical Editions
-------------------------------------

.. source-directory::
   :sort: year
