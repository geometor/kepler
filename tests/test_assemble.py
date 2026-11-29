"""Tests for ``geometor.kepler.assemble`` and *Strena* auditable folio pipeline."""

from __future__ import annotations

import re
from pathlib import Path

from geometor.kepler.assemble import (
    PROVENANCE_BEGIN,
    PROVENANCE_END,
    assemble_edition,
    collect_edition_folios,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_strena_structure_audit_and_dry_run_assembly() -> None:
    report = assemble_edition("strena_sexangula", repo_root=PROJECT_ROOT, write=False)
    audit = report["audit"]

    assert audit["has_structure_map"] is True
    assert audit["total_scans"] == 64
    assert audit["content_folios"] == 23
    assert audit["non_content_folios"] == 41
    assert audit["unmapped_scans"] == []
    assert audit["missing_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["total_graphics"] == 5
    assert audit["missing_crops"] == []
    assert audit["missing_svgs"] == []
    assert audit["ok"] is True

    unit_ids = [u["unit_id"] for u in report["units"]]
    assert unit_ids == [
        "strena_sexangula/sec_01",
        "strena_sexangula/sec_02",
        "strena_sexangula/sec_03",
        "strena_sexangula/sec_04",
    ]


def test_strena_unit_break_splits_folio_0028_cleanly() -> None:
    grouped = collect_edition_folios(PROJECT_ROOT, "strena_sexangula")
    sec1_ids = [r.folio_id for r in grouped["strena_sexangula/sec_01"]]
    sec2_ids = [r.folio_id for r in grouped["strena_sexangula/sec_02"]]

    assert sec1_ids == ["0025", "0026", "0027", "0028"]
    assert sec2_ids == ["0028", "0029", "0030"]

    sec1_0028 = grouped["strena_sexangula/sec_01"][-1]
    sec2_0028 = grouped["strena_sexangula/sec_02"][0]
    assert sec1_0028.body_blocks[-1].endswith("excursus iste.")
    assert sec2_0028.body_blocks[0].startswith("Si ex Geometris quaeras")


def test_strena_compiled_tracks_have_zero_split_words_and_pure_historical_plates() -> None:
    strena_dir = PROJECT_ROOT / "docsrc" / "strena_sexangula"
    split_word_re = re.compile(r"[A-Za-z]-\s*\n+\s*\.\.\s+folio::")

    for sec in ("sec_01", "sec_02", "sec_03", "sec_04"):
        for fname in ("index.rst", "la.rst"):
            txt = (strena_dir / sec / fname).read_text(encoding="utf-8")
            assert not split_word_re.search(txt), f"Split word across folio break in {sec}/{fname}"
            assert "/_static/figures/fig0" not in txt, (
                f"Modern explanatory diagram should live in summary.rst, not {sec}/{fname}"
            )

        notes_txt = (strena_dir / sec / "notes.rst").read_text(encoding="utf-8")
        assert PROVENANCE_BEGIN in notes_txt and PROVENANCE_END in notes_txt
        assert "Primary-Source Folio Traceability" in notes_txt

    # Verify all 5 healed cross-folio hyphenated words appear intact in Latin tracks
    sec2_la = (strena_dir / "sec_02" / "la.rst").read_text(encoding="utf-8")
    assert "senis alveis" in sec2_la

    sec4_la = (strena_dir / "sec_04" / "la.rst").read_text(encoding="utf-8")
    for healed in ("frigus sit Natura", "documentis probari", "relinquatur vacuum", "Bollensium Icosaedri"):
        assert healed in sec4_la, f"Expected healed cross-folio word {healed!r} in sec_04/la.rst"
    assert "[#f_polyxena]_" in sec4_la

    # Verify English sec_03 uses interactive :g: roles wired to calibrated SVGs
    sec3_en = (strena_dir / "sec_03" / "index.rst").read_text(encoding="utf-8")
    for token in (":g:`A <0031.g1:A>`", ":g:`B <0031.g1:B>`", ":g:`E <0032.g1:E>`"):
        assert token in sec3_en
