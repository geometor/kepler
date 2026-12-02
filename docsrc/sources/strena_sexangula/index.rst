:type: source_record
:author: Johannes Kepler
:year: 1611
:languages: Latin, English
:card_image: strena_sexangula/0023.g1.png
:media_style: dark-plate
:description: 64 archival folios of the 24-page 1611 Frankfurt quarto, 3 calibrated lattice SVGs, and inverted Tampach woodcut plates.

.. _sources-strena-sexangula:

============================================
The Six-Cornered Snowflake — Sources & Build
============================================

.. rubric:: *Strena seu de Nive Sexangula* (Frankfurt am Main, 1611)

The Journey
-----------

The primary witness is Godefrid Tampach's 1611 Frankfurt quarto comprising **64 scanned folios**: 1 title page carrying Tampach's woodcut printer's device (fol. ``0023``), 22 body pages of Kepler's New Year's gift to Johannes Matthäus Wackher von Wackenfels, and 41 flyleaves and archive stamps from the bound volume. Readings are collated against Christian Frisch's critical edition in *Opera Omnia* Vol. VII (1868, pp. 715–730).

Semantic Assembly & Graphics
----------------------------

* **Four-Track Assembly** — Vision-transcribed folio files (``resources/strena_sexangula/folios/``) compile deterministically via ``publish assemble`` into 4 thematic sections across *English · Latin · Summary · Notes*, preserving exact 1611 signatures and folio links on every page.
* **Calibrated Vectors & Plates** — 3 sphere-packing and crystal-symmetry diagrams are calibrated as interactive ``.euclid-graphic`` SVGs (18 inline ``:g:`` bindings); 2 woodcut ornaments—including the title-page printer's device—are preserved as inverted archival plates.

.. include:: _stats.rst.inc

Canonical IDs & Specimen Pages
------------------------------

Canonical identifiers divide the continuous 1611 essay into four topical sections: ``§ 1``–``§ 4``.

* :doc:`§ 3 — Pomegranate Sphere Close-Packing </strena_sexangula/sec_03/index>` — Calibrated rhombic-lattice SVGs supporting Kepler's close-packing conjecture.
* :doc:`§ 4 — Five-Petalled Flowers & Six-Cornered Snow </strena_sexangula/sec_04/index>` — Fibonacci convergence to :math:`\phi` and hexagonal crystal geometry.
* :doc:`§ 1 — Folio Audit Trail </strena_sexangula/sec_01/notes>` — Primary-source GitHub traceability for folios ``0025``–``0028``.

Primary Witnesses & Critical Editions
-------------------------------------

.. source-directory::
   :sort: year
