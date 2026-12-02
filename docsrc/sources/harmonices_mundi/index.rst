:type: source_record
:author: Johannes Kepler
:year: 1619
:languages: Latin, Greek, English
:card_image: harmonices_mundi/liber_v/cap_06/0299.g1.png
:media_style: dark-plate
:description: 358 archival folios across Books I–V (Linz 1619), 108 atomic units, 7 calibrated SVGs, 22 inverted plates, and Just-Intonation Audio Studio.

.. _sources-harmonices-mundi:

==========================================
The Harmony of the World — Sources & Build
==========================================

.. rubric:: *Harmonices Mundi Libri V* (Linz: Tampach / Plancus, 1619)

The Journey
-----------

The primary witness is Johann Planck's 1619 Linz folio edition comprising **358 scanned folios**: 10 frontmatter leaves, 319 body pages spanning Books I–V, and 29 blank and archive leaves. The transcription preserves Kepler's polytonic Greek quotations from Euclid and Proclus and is collated against Christian Frisch's critical edition in *Opera Omnia* Vol. V (1864, pp. 75–334).

Semantic Assembly & Graphics
----------------------------

* **Four-Track Assembly** — Vision-transcribed folio files (``resources/harmonices_mundi/folios/``) compile deterministically via ``publish assemble`` into 108 atomic units across five sub-books (*English · Latin · Summary · Notes*), uniting polygon constructibility (Book I), tilings and polyhedra (Book II), 5-limit Just Intonation (Book III), celestial aspects (Book IV), and the Harmonic Third Law (Book V).
* **Calibrated Vectors & Plates** — 7 geometric constructions are calibrated as interactive ``.euclid-graphic`` SVGs (33 inline ``:g:``/``:eq:`` bindings); 22 copperplates and woodcuts—including *Figura Aa*, the stellated dodecahedra, and the engraved planetary melodies on fol. ``0299``—are rendered as dark-mode inverted archival plates.
* **Acoustic Synthesis** — Kepler's engraved planetary scales and four universal creation chords are synthesized in pure Just Intonation inside the :ref:`Celestial Music Studio <harmonices-audio-studio>`.

.. include:: _stats.rst.inc

Canonical IDs & Specimen Pages
------------------------------

Canonical identifiers encode book, element type, and Roman numeral: ``Dedicatio``, ``I.Def. I``–``I.Prop. L``, ``II.Def.``–``II.Prop. XXVIII``, and ``III.Cap. I``–``V.Cap. IX``.

* :doc:`Book I, Prop. XLV — The Regular Heptagon </harmonices_mundi/liber_i/prop_45/index>` — Calibrated ``.euclid-graphic`` vector figures for Kepler's non-constructibility argument.
* :doc:`Book II, Figura Aa — Pentagram-Decagon Tiling </harmonices_mundi/liber_ii/figura_aa/index>` — Inverted 1619 copperplate of Kepler's aperiodic-seed planar congruence.
* :doc:`Book V, Cap. VI — Planetary Melodies </harmonices_mundi/liber_v/cap_06/index>` — Folio ``0299`` musical engraving paired with live Just-Intonation playback.
* :doc:`Book V, Cap. III (Prop. VIII) — Folio Audit Trail </harmonices_mundi/liber_v/cap_03_prop_08/notes>` — GitHub folio traceability for the Harmonic Third Law (:math:`T^2 \propto a^3`).

Primary Witnesses & Critical Editions
-------------------------------------

.. source-directory::
   :sort: year
