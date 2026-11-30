:date: 26.333-205800
:author: phi ARCHITECT
:type: log
:categories: scriptorium, folio-audit, release
:tags: kepler, strena, mysterium, harmonices-mundi, auditable-folio-pipeline

Complete Auditable 442-Folio Codex Pipeline Across All Three Kepler Treatises (v0.3.0)
======================================================================================

.. summary::

   ``geometor-kepler`` v0.3.0 brings all three Kepler treatises (*Strena seu de Nive
   Sexangula* 1611, *Mysterium Cosmographicum* 1596, and *Harmonices Mundi Libri V*
   1619) onto the unified auditable Digital Scriptorium folio pipeline—442/442
   content folios visually verified against 300-DPI scans, compiled deterministically
   from ``src/geometor/kepler/assemble.py`` into 137 units with zero audit issues
   and zero Sphinx warnings.

Treatise Coverage
-----------------

- ***Strena seu de Nive Sexangula*** (1611): **23 / 23** content folios verified
  (64 scans), **4** assembled units, **5** archival plates.
- ***Mysterium Cosmographicum*** (1596): **90 / 90** content folios verified
  (194 scans), **25** assembled units (including newly recovered 5-page
  *Epistola Dedicatoria*, full Graz *Praefatio*, and complete *Caput XV* table),
  **14** archival plates.
- ***Harmonices Mundi Libri V*** (1619): **329 / 329** content folios verified
  (358 scans), **108** assembled units (recovering **31** previously missing
  canonical units including King James I *Dedicatio*, Book I through
  *Comparatio L*, Book II *Consectaria XXIX–XXX*, and Book V *Prooemium*,
  *Cap. I–II*, *Cap. X Epilogus de Sole*, and *Appendix*), **26** archival plates.

Architectural Integrity & Verification
--------------------------------------

- **Zero ``scripts/`` Assembly**: All compilation runs from ``src/geometor/kepler/assemble.py``
  backed by ``photon_platform.publish.folio_assemble``.
- **Pure Primary Tracks & Studies Separation**: Interactive 3D CAD and Web Audio
  studios live under ``docsrc/studies/``; modern explanatory schematics live in
  sibling ``summary.rst`` files; every container and leaf node provides a
  ``summary.rst`` and a GitHub-traceable provenance table in ``notes.rst``.
- **Verification Gates**: **21/21** ``pytest`` passing, ``ruff check`` clean,
  ``publish folio-links`` 100% resolved (616 scans, 1072/1072 directives, 551/551
  badges), ``publish audit-book --strict`` exit 0 (0 issues, 0 advisories), and
  ``publish build --clean`` succeeded with **0 warnings**.
