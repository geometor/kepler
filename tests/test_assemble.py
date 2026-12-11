"""Tests for ``geometor.kepler.assemble`` and the auditable Kepler folio pipeline."""

from __future__ import annotations

import re
from pathlib import Path

from geometor.kepler.assemble import (
    EDITIONS,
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
    assert report["ok"] is True
    assert report["diffs"] == []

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
        assert ".. container:: provenance-colophon" in notes_txt
        assert "**Archival Provenance:**" in notes_txt
        assert "Primary-Source Folio Traceability" not in notes_txt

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


def test_mysterium_structure_audit_and_dry_run_assembly() -> None:
    report = assemble_edition("mysterium_cosmographicum", repo_root=PROJECT_ROOT, write=False)
    audit = report["audit"]

    assert audit["has_structure_map"] is True
    assert audit["total_scans"] == 194
    assert audit["content_folios"] == 90
    assert audit["non_content_folios"] == 104
    assert audit["unmapped_scans"] == []
    assert audit["missing_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["total_graphics"] == 14
    assert audit["missing_crops"] == []
    assert audit["missing_svgs"] == []
    assert audit["ok"] is True
    assert report["ok"] is True
    assert report["diffs"] == []

    unit_ids = [u["unit_id"] for u in report["units"]]
    assert unit_ids == [
        "mysterium_cosmographicum/dedicatoria",
        "mysterium_cosmographicum/praefatio",
        *(f"mysterium_cosmographicum/cap_{i:02d}" for i in range(1, 24)),
    ]


def test_mysterium_compiled_tracks_purity_and_key_recoveries() -> None:
    mc_dir = PROJECT_ROOT / "docsrc" / "mysterium_cosmographicum"
    split_word_re = re.compile(r"[A-Za-z]-\s*\n+\s*\.\.\s+folio::")

    units = ("dedicatoria", "praefatio", *(f"cap_{i:02d}" for i in range(1, 24)))
    for unit in units:
        for fname in ("index.rst", "la.rst"):
            txt = (mc_dir / unit / fname).read_text(encoding="utf-8")
            assert not split_word_re.search(txt), f"Split word across folio break in {unit}/{fname}"
            assert "/_static/figures/fig0" not in txt, (
                f"Modern explanatory diagram should live in summary.rst, not {unit}/{fname}"
            )

        notes_txt = (mc_dir / unit / "notes.rst").read_text(encoding="utf-8")
        assert PROVENANCE_BEGIN in notes_txt and PROVENANCE_END in notes_txt
        assert ".. container:: provenance-colophon" in notes_txt
        assert "**Archival Provenance:**" in notes_txt
        assert "Primary-Source Folio Traceability" not in notes_txt

    # Key 1596 scan recoveries verified in compiled Latin tracks
    cap1_la = (mc_dir / "cap_01" / "la.rst").read_text(encoding="utf-8")
    assert "demonstravit, & quod ex eo" in cap1_la
    assert "adiunctis parallelis schematibus" in cap1_la

    cap5_la = (mc_dir / "cap_05" / "la.rst").read_text(encoding="utf-8")
    assert "& alicubi" in cap5_la

    cap12_la = (mc_dir / "cap_12" / "la.rst").read_text(encoding="utf-8")
    assert "Quater tria decies faciunt summam centum & viginti." in cap12_la

    cap15_la = (mc_dir / "cap_15" / "la.rst").read_text(encoding="utf-8")
    assert "23345" in cap15_la and "H B T" in cap15_la and "4 39 ♑" in cap15_la

    # Verify split-folio graphic routing on 0068 (0068.g1 routes to cap_17, vector-only in docsrc/)
    assert not (mc_dir / "cap_16" / "0068.g1.png").exists()
    assert not (mc_dir / "cap_17" / "0068.g1.png").exists()
    assert (mc_dir / "cap_17" / "0068.g1.svg").is_file()


def test_harmonices_structure_audit_and_dry_run_assembly() -> None:
    report = assemble_edition("harmonices_mundi", repo_root=PROJECT_ROOT, write=False)
    audit = report["audit"]

    assert audit["has_structure_map"] is True
    assert audit["total_scans"] == 358
    assert audit["content_folios"] == 329
    assert audit["non_content_folios"] == 29
    assert audit["unmapped_scans"] == []
    assert audit["missing_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["total_graphics"] == 48
    assert audit["missing_crops"] == []
    assert audit["missing_svgs"] == []
    assert audit["ok"] is True
    assert report["ok"] is True
    assert report["diffs"] == []

    unit_ids = [u["unit_id"] for u in report["units"]]
    assert len(unit_ids) == 108
    assert unit_ids[0] == "harmonices_mundi/dedicatio"
    assert unit_ids[-1] == "harmonices_mundi/liber_v/appendix"
    for expected_uid in (
        "harmonices_mundi/liber_i/def_26",
        "harmonices_mundi/liber_i/prop_45",
        "harmonices_mundi/liber_i/comparatio_50",
        "harmonices_mundi/liber_ii/consectarium_29",
        "harmonices_mundi/liber_ii/consectarium_30",
        "harmonices_mundi/liber_iii/cap_01",
        "harmonices_mundi/liber_iv/cap_01",
        "harmonices_mundi/liber_v/prooemium",
        "harmonices_mundi/liber_v/cap_01",
        "harmonices_mundi/liber_v/cap_02",
        "harmonices_mundi/liber_v/cap_03_prop_08",
        "harmonices_mundi/liber_v/cap_06",
        "harmonices_mundi/liber_v/cap_10",
    ):
        assert expected_uid in unit_ids


def test_harmonices_compiled_tracks_purity_and_key_recoveries() -> None:
    report = assemble_edition("harmonices_mundi", repo_root=PROJECT_ROOT, write=False)
    docsrc_dir = PROJECT_ROOT / "docsrc"
    split_word_re = re.compile(r"[A-Za-z]-\s*\n+\s*\.\.\s+folio::")

    for unit in report["units"]:
        unit_dir = docsrc_dir / unit["unit_id"]
        for fname in ("index.rst", "la.rst"):
            txt = (unit_dir / fname).read_text(encoding="utf-8")
            assert not split_word_re.search(txt), f"Split word across folio break in {unit['unit_id']}/{fname}"
            assert "/_static/figures/fig0" not in txt, (
                f"Modern explanatory diagram should live in summary.rst, not {unit['unit_id']}/{fname}"
            )

        notes_txt = (unit_dir / "notes.rst").read_text(encoding="utf-8")
        assert PROVENANCE_BEGIN in notes_txt and PROVENANCE_END in notes_txt
        assert ".. container:: provenance-colophon" in notes_txt
        assert "**Archival Provenance:**" in notes_txt
        assert "Primary-Source Folio Traceability" not in notes_txt

    hm_dir = docsrc_dir / "harmonices_mundi"
    # Key 1619 Linz editio princeps recoveries verified in compiled Latin tracks
    ded_la = (hm_dir / "dedicatio" / "la.rst").read_text(encoding="utf-8")
    assert "IACOBUM, Magnae Britanniae" in ded_la
    assert "IOHANNES KEPPLERUS." in ded_la

    comp50_la = (hm_dir / "liber_i" / "comparatio_50" / "la.rst").read_text(encoding="utf-8")
    assert "*FINIS Libri I.*" in comp50_la

    cons30_la = (hm_dir / "liber_ii" / "consectarium_30" / "la.rst").read_text(encoding="utf-8")
    assert "**FINIS LIBRI II.**" in cons30_la

    cap6_la = (hm_dir / "liber_v" / "cap_06" / "la.rst").read_text(encoding="utf-8")
    assert "Notarum intermediarum." in cap6_la
    assert "MIseriam & FAmem" in cap6_la
    assert (hm_dir / "liber_v" / "cap_06" / "0299.g1.png").is_file()
    assert not (hm_dir / "liber_v" / "cap_06" / "0299.g1.svg").exists()
    assert (hm_dir / "liber_ii" / "prop_27" / "0085.g1.svg").is_file()
    assert ".. folio::" not in cap6_la
    assert ":folios:" in cap6_la

    cap10_la = (hm_dir / "liber_v" / "cap_10" / "la.rst").read_text(encoding="utf-8")
    assert "IN SOLE POSUIT TABERNACULUM." in cap10_la
    assert "Πυρὸς νοεροῦ βασιλέα" in cap10_la

    app_la = (hm_dir / "liber_v" / "appendix" / "la.rst").read_text(encoding="utf-8")
    assert "D. Roberti de Fluctibus Medici Oxoniensis" in app_la
    assert "EMENDANDA" in app_la or "Emendanda" in app_la


def _extract_subtitle(path: Path) -> str:
    """Return the first-class ``:subtitle:`` field value in ``path`` if present."""
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.startswith(":subtitle:"):
            return ln.split(":subtitle:", 1)[1].strip()
    return ""


def _extract_h1(path: Path) -> tuple[str, int]:
    """Return ``(title, underline_len)`` for the first RST H1 heading in ``path``."""
    lines = path.read_text(encoding="utf-8").splitlines()
    for i in range(len(lines) - 1):
        s = lines[i].strip()
        nxt = lines[i + 1].strip()
        if s and not s.startswith((":", "..")) and nxt and len(nxt) >= 3 and set(nxt) == {"="}:
            return s, len(nxt)
    raise AssertionError(f"No H1 heading found in {path}")


def test_title_parity_and_heading_hygiene_across_all_books() -> None:
    docsrc = PROJECT_ROOT / "docsrc"
    year_re = re.compile(r"\b(?:159\d|16\d\d)\b")
    track_suffix_re = re.compile(r"—\s*(?:Latin|English)\b")
    allcaps_prefix_re = re.compile(
        r"\b(?:CHAPTER|PROPOSITION|DEFINITION|COROLLARY|SECTION|BOOK|CAPUT|SECTIO|DEFINITIO|PROPOSITIO)\b"
    )
    english_on_latin_re = re.compile(
        r"\b(?:Chapter|Proposition|Definition|Corollary|Section|Part|Preface|Letter|Epistle)\b"
    )

    unit_dirs: list[Path] = [
        docsrc / u.rel_docsrc
        for spec in EDITIONS.values()
        for u in spec.units
    ]
    unit_dirs.append(docsrc / "epistola_1597")

    for unit_dir in unit_dirs:
        for track in ("index.rst", "la.rst", "summary.rst", "notes.rst"):
            fpath = unit_dir / track
            h1, ul_len = _extract_h1(fpath)
            rel = fpath.relative_to(docsrc).as_posix()
            assert ul_len >= len(h1), f"Short underline in {rel}: {h1!r}"
            assert ":math:" not in h1, f":math: in H1 of {rel}: {h1!r}"
            assert "*" not in h1, f"RST emphasis markup in H1 of {rel}: {h1!r}"
            assert not year_re.search(h1), f"Year citation in H1 of {rel}: {h1!r}"
            assert not track_suffix_re.search(h1), f"Track suffix in H1 of {rel}: {h1!r}"
            assert not allcaps_prefix_re.search(h1), f"ALL-CAPS prefix in H1 of {rel}: {h1!r}"
            assert "(Finis " not in h1, f"Editorial Finis tag in H1 of {rel}: {h1!r}"
            if track == "la.rst":
                assert not english_on_latin_re.search(h1), (
                    f"English title token on Latin track {rel}: {h1!r}"
                )

    # Strena Sexangula: continuous unbroken 1611 epistle — zero invented Sectio headings
    for idx, roman in enumerate(("I", "II", "III", "IV"), start=1):
        sec_dir = docsrc / "strena_sexangula" / f"sec_0{idx}"
        en_h1, _ = _extract_h1(sec_dir / "index.rst")
        la_h1, _ = _extract_h1(sec_dir / "la.rst")
        assert en_h1 == f"Part {roman}"
        assert la_h1 == f"Pars {roman}"
        assert "Sectio" not in la_h1

    # Harmonices Mundi Books I & II: unheaded items carry exact structural labels (no editorial glosses)
    hm_dir = docsrc / "harmonices_mundi"
    headed_i_ii = {
        "harmonices_mundi/liber_i/prooemium",
        "harmonices_mundi/liber_i/def_26",
        "harmonices_mundi/liber_i/comparatio_50",
        "harmonices_mundi/liber_ii/definitiones",
    }
    for u in EDITIONS["harmonices_mundi"].units:
        if not u.unit_id.startswith(("harmonices_mundi/liber_i/", "harmonices_mundi/liber_ii/")):
            continue
        if u.unit_id in headed_i_ii:
            continue
        udir = docsrc / u.rel_docsrc
        en_h1, _ = _extract_h1(udir / "index.rst")
        la_h1, _ = _extract_h1(udir / "la.rst")
        assert "—" not in en_h1 and ":" not in en_h1, f"Editorial gloss in {u.unit_id}/index.rst: {en_h1!r}"
        assert "—" not in la_h1 and ":" not in la_h1, f"Editorial gloss in {u.unit_id}/la.rst: {la_h1!r}"

    # Verify key primary-source witness rubrics across all 4 books (H1 + :subtitle: separation)
    assert _extract_h1(hm_dir / "liber_i" / "def_26" / "la.rst")[0] == "Definitio XXVI et Comparatio"
    assert _extract_h1(hm_dir / "liber_i" / "def_26" / "index.rst")[0] == "Definition XXVI and Comparison"
    assert _extract_h1(hm_dir / "liber_i" / "comparatio_50" / "la.rst")[0] == "L. Comparatio Figurarum"
    assert _extract_subtitle(hm_dir / "liber_i" / "comparatio_50" / "la.rst") == "seu divisionum circuli"
    assert _extract_h1(hm_dir / "liber_i" / "comparatio_50" / "index.rst")[0] == "L. Comparison of Figures"
    assert _extract_subtitle(hm_dir / "liber_i" / "comparatio_50" / "index.rst") == "or Divisions of the Circle"
    assert _extract_h1(hm_dir / "liber_iii" / "cap_16" / "la.rst")[0] == "Caput XVI"
    assert (
        _extract_subtitle(hm_dir / "liber_iii" / "cap_16" / "la.rst")
        == "Quid sit Cantus per Harmoniam, seu figuratus"
    )
    assert _extract_h1(hm_dir / "liber_iii" / "cap_16" / "index.rst")[0] == "Chapter XVI"
    assert (
        _extract_subtitle(hm_dir / "liber_iii" / "cap_16" / "index.rst")
        == "What Song Through Harmony, or Figured Song, Is"
    )
    assert _extract_h1(hm_dir / "liber_v" / "cap_03_prop_08" / "la.rst")[0] == "Caput III"
    assert (
        _extract_subtitle(hm_dir / "liber_v" / "cap_03_prop_08" / "la.rst")
        == "Summa doctrinae Astronomicae, necessaria ad contemplationem Harmoniarum coelestium"
    )
    assert _extract_h1(hm_dir / "liber_v" / "cap_08" / "la.rst")[0] == "Caput VIII"
    assert (
        _extract_subtitle(hm_dir / "liber_v" / "cap_08" / "la.rst")
        == "Quis in concordantiis coelestibus Discanti, quis Alti, quis Tenoris, quis Bassi vicem obeat?"
    )

    mc_dir = docsrc / "mysterium_cosmographicum"
    assert "Et explicatio hypothesium Copernici" in _extract_subtitle(mc_dir / "cap_01" / "la.rst")
    assert "et quod terra recte locata sit" in _extract_subtitle(mc_dir / "cap_03" / "la.rst")
    assert "demonstrata ex corporibus cognatio planetarum mutua" in _extract_subtitle(mc_dir / "cap_09" / "la.rst")
    assert "et de materia corporum et orbium" in _extract_subtitle(mc_dir / "cap_16" / "la.rst")
    assert "προσθαφαιρέσεων ex corporibus a Copernicanis in genere" in _extract_subtitle(mc_dir / "cap_18" / "la.rst")

    ep_dir = docsrc / "epistola_1597"
    assert _extract_h1(ep_dir / "index.rst")[0] == "Letter to Michael Mästlin"
    assert _extract_h1(ep_dir / "la.rst")[0] == "Epistola ad Michaelem Mästlinum"


def test_strena_assembles_cleanly_from_empty_docsrc(tmp_path: Path) -> None:
    """Zero pre-existing docsrc is required: assembly compiles 100% of Strena strictly from resources."""
    import shutil

    shutil.copytree(
        PROJECT_ROOT / "resources" / "strena_sexangula",
        tmp_path / "resources" / "strena_sexangula",
    )
    assert not (tmp_path / "docsrc").exists()

    written = assemble_edition("strena_sexangula", repo_root=tmp_path, write=True)
    assert written["ok"] is True
    doc_strena = tmp_path / "docsrc" / "strena_sexangula"
    assert len(list(doc_strena.rglob("*.rst"))) == 19
    assert (doc_strena / "0023.g1.png").is_file()

    check = assemble_edition("strena_sexangula", repo_root=tmp_path, write=False)
    assert check["ok"] is True
    assert check["diffs"] == []


def test_sources_tree_has_no_generated_stats_includes() -> None:
    sources_dir = PROJECT_ROOT / "docsrc" / "sources"
    assert list(sources_dir.rglob("*_stats.rst.inc")) == []
