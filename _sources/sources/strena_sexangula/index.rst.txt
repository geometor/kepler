:type: source_record
:author: Johannes Kepler
:year: 1611
:languages: Latin, English
:card_image: strena_sexangula/0023.g1.png
:media_style: dark-plate
:description: Archival witness of the 1611 Frankfurt quarto, calibrated sphere-packing lattice SVGs, and inverted Tampach woodcut plates.

.. _sources-strena-sexangula:

============================================
The Six-Cornered Snowflake — Sources & Build
============================================

.. rubric:: *Strena seu de Nive Sexangula* (Frankfurt am Main, 1611)

The Journey
-----------

The primary witness is Godefrid Tampach's 1611 Frankfurt quarto of Kepler's New Year's gift to Johannes Matthäus Wackher von Wackenfels (bound in an archival volume with flyleaves and library stamps), collated against Christian Frisch's critical edition in *Opera Omnia* Vol. VII (1868, pp. 715–730).

Semantic Assembly & Graphics
----------------------------

* **Four-Track Assembly** — Vision-transcribed folio files (``resources/strena_sexangula/folios/``) compile deterministically via ``publish assemble`` into thematic sections across *English · Latin · Summary · Notes*, preserving exact 1611 signatures and folio links on every page.
* **Calibrated Vectors & Plates** — Sphere-packing and crystal-symmetry diagrams are calibrated as interactive ``.euclid-graphic`` SVGs with inline ``:g:`` bindings; woodcut ornaments—including Tampach's title-page printer's device (fol. ``0023``)—are preserved as inverted archival plates.

.. include:: _stats.rst.inc

Specimen Pages
--------------

* :doc:`§ 3 — Pomegranate Sphere Close-Packing </strena_sexangula/sec_03/index>` — Calibrated rhombic-lattice SVGs supporting Kepler's close-packing conjecture.
* :doc:`§ 4 — Five-Petalled Flowers & Six-Cornered Snow </strena_sexangula/sec_04/index>` — Fibonacci convergence to :math:`\phi` and hexagonal crystal geometry.
* :doc:`§ 1 — Folio Audit Trail </strena_sexangula/sec_01/notes>` — Primary-source GitHub traceability for the opening 1611 folios.

Primary Witnesses & Critical Editions
-------------------------------------

.. source-directory::
   :sort: year
