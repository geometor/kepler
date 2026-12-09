:date: 26.342-193000
:author: phi
:type: log
:tags: release, v0.4.0

===================================================================================
Pure Resource-Root Assembly, Standalone 3-Book Editions & Zero Folio Leaks (v0.4.0)
===================================================================================

* **changed**: Migrated all 3 editions (``strena_sexangula``, ``mysterium_cosmographicum``, ``harmonices_mundi``) to 100% resource-root assembly from ``resources/<edition>/{structure_map.json,en,summary,notes,apparatus}``, exporting all 61 chapter ``:subtitle:`` fields out of Python into JSON and eliminating in-place ``docsrc/`` reads in ``assemble.py``.
* **fixed**: Restored Latin/English structural, heading, and diagram parity across all 3 editions (including ``.. enunciation::`` blank-line formatting on ``harmonices_mundi`` folios and ``archival-plate`` class deduplication) and removed reading-track ``fol. 0xxx`` leaks.
* **verified**: Added empty-``docsrc`` assembly test in ``tests/test_assemble.py`` (**24/24 tests pass**), zero-diff ``publish assemble --check``, and zero-warning clean Sphinx HTML builds.
