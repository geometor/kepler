"""Folio-to-codex deterministic assembly pipeline for GEOMETOR Kepler.

Compiles visually vetted per-folio transcriptions under ``resources/<edition>/folios/``
into de-paginated multi-track Book Codex sources under ``docsrc/<edition>/``, synchronizes
cropped archival woodcuts (``.g<k>.png``) and calibrated ``.euclid-graphic`` vectorizations
(``.g<k>.svg``), and injects live GitHub scholar-audit provenance tables into unit ``notes.rst``
files.

Usage::

    python -m geometor.kepler.assemble --edition strena_sexangula
    python -m geometor.kepler.assemble --edition strena_sexangula --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        parse_folio_rst,
        render_provenance_table,
        sync_unit_graphics,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        parse_folio_rst,
        render_provenance_table,
        sync_unit_graphics,
    )

PROVENANCE_BEGIN = ".. BEGIN FOLIO PROVENANCE"
PROVENANCE_END = ".. END FOLIO PROVENANCE"
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s+(\S+)\s*$")

GH_ORG = "geometor"
GH_REPO = "kepler"
GH_BRANCH = "main"


@dataclass(frozen=True)
class UnitSpec:
    """Declarative mapping for a compiled Book Codex unit."""

    unit_id: str
    rel_docsrc: str
    heading: str
    canonical_id: str
    order: int
    anchor: str
    extra_anchors: tuple[str, ...] = ()
    track_filename: str = "la.rst"
    track_type: str = "la"
    rst_class: str = "latin-source"
    skip_leading_headings: bool = True


@dataclass(frozen=True)
class EditionSpec:
    """Configuration for a Kepler book edition compiled from vetted per-folio assets."""

    edition_slug: str
    docsrc_subdir: str
    title_folio_id: str = ""
    units: tuple[UnitSpec, ...] = field(default_factory=tuple)


EDITIONS: dict[str, EditionSpec] = {
    "strena_sexangula": EditionSpec(
        edition_slug="strena_sexangula",
        docsrc_subdir="strena_sexangula",
        title_folio_id="0023",
        units=(
            UnitSpec(
                unit_id="strena_sexangula/sec_01",
                rel_docsrc="strena_sexangula/sec_01",
                heading=(
                    "Sectio I: Ad Illustrem D. Ioannem Matthaeum Wackherium "
                    "a Wackenfels — De Stella Nivea"
                ),
                canonical_id="§ 1",
                order=1,
                anchor="strena-sec_01-la",
                extra_anchors=("unit-2-strena-snowflake-la",),
            ),
            UnitSpec(
                unit_id="strena_sexangula/sec_02",
                rel_docsrc="strena_sexangula/sec_02",
                heading="Sectio II: De Apum Alveolis & Inventione Duorum Corporum Rhombicorum",
                canonical_id="§ 2",
                order=2,
                anchor="strena-sec_02-la",
            ),
            UnitSpec(
                unit_id="strena_sexangula/sec_03",
                rel_docsrc="strena_sexangula/sec_03",
                heading="Sectio III: De Malo Granato & Coaptatione Globulorum Arctissima",
                canonical_id="§ 3",
                order=3,
                anchor="strena-sec_03-la",
            ),
            UnitSpec(
                unit_id="strena_sexangula/sec_04",
                rel_docsrc="strena_sexangula/sec_04",
                heading="Sectio IV: De Floribus Quinquefoliis & Nive Sexangula",
                canonical_id="§ 4",
                order=4,
                anchor="strena-sec_04-la",
            ),
        ),
    ),
    "mysterium_cosmographicum": EditionSpec(
        edition_slug="mysterium_cosmographicum",
        docsrc_subdir="mysterium_cosmographicum",
        title_folio_id="0006",
        units=(
            UnitSpec(
                unit_id="mysterium_cosmographicum/dedicatoria",
                rel_docsrc="mysterium_cosmographicum/dedicatoria",
                heading="Epistola Dedicatoria — Ad Illustres Styriae Ordines (1596)",
                canonical_id="Dedicatoria",
                order=0,
                anchor="mc-dedicatoria-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/praefatio",
                rel_docsrc="mysterium_cosmographicum/praefatio",
                heading="Praefatio ad Lectorem (De Inventione Graecensi, 19 Julii 1595)",
                canonical_id="Praefatio",
                order=1,
                anchor="mc-praefatio-la",
                extra_anchors=("unit-1-mysterium-cosmographicum-la",),
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_01",
                rel_docsrc="mysterium_cosmographicum/cap_01",
                heading="Caput I — Quibus Rationibus Copernici Hypotheses Fiant Consentaneae",
                canonical_id="Cap. I",
                order=2,
                anchor="mc-cap_01-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_02",
                rel_docsrc="mysterium_cosmographicum/cap_02",
                heading="Caput II — Primaria Demonstrationis Delineatio",
                canonical_id="Cap. II",
                order=3,
                anchor="mc-cap_02-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_03",
                rel_docsrc="mysterium_cosmographicum/cap_03",
                heading="Caput III — Quod Haec Quinque Corpora in Duos Ordines Distinguantur",
                canonical_id="Cap. III",
                order=4,
                anchor="mc-cap_03-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_04",
                rel_docsrc="mysterium_cosmographicum/cap_04",
                heading="Caput IV — Quare Tria Corpora Terram Ambiant, Duo Reliqua Induant",
                canonical_id="Cap. IV",
                order=5,
                anchor="mc-cap_04-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_05",
                rel_docsrc="mysterium_cosmographicum/cap_05",
                heading="Caput V — Quòd Cubus Primum Corporum, et Inter Altissimos Planetas",
                canonical_id="Cap. V",
                order=6,
                anchor="mc-cap_05-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_06",
                rel_docsrc="mysterium_cosmographicum/cap_06",
                heading="Caput VI — Quòd Inter Iovem et Martem Pyramis",
                canonical_id="Cap. VI",
                order=7,
                anchor="mc-cap_06-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_07",
                rel_docsrc="mysterium_cosmographicum/cap_07",
                heading="Caput VII — De Secundariorum Ordine et Proprietatibus",
                canonical_id="Cap. VII",
                order=8,
                anchor="mc-cap_07-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_08",
                rel_docsrc="mysterium_cosmographicum/cap_08",
                heading="Caput VIII — Quòd Octaedron Sit Intra Venerem et Mercurium",
                canonical_id="Cap. VIII",
                order=9,
                anchor="mc-cap_08-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_09",
                rel_docsrc="mysterium_cosmographicum/cap_09",
                heading="Caput IX — Distributa Corpora Inter Planetas et Proprietates Aptatae",
                canonical_id="Cap. IX",
                order=10,
                anchor="mc-cap_09-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_10",
                rel_docsrc="mysterium_cosmographicum/cap_10",
                heading="Caput X — De Origine Numerorum Nobilium",
                canonical_id="Cap. X",
                order=11,
                anchor="mc-cap_10-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_11",
                rel_docsrc="mysterium_cosmographicum/cap_11",
                heading="Caput XI — De Situ Corporum et Origine Zodiaci",
                canonical_id="Cap. XI",
                order=12,
                anchor="mc-cap_11-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_12",
                rel_docsrc="mysterium_cosmographicum/cap_12",
                heading="Caput XII: Divisio Zodiaci, et Aspectus",
                canonical_id="Cap. XII",
                order=13,
                anchor="mc-cap_12-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_13",
                rel_docsrc="mysterium_cosmographicum/cap_13",
                heading="Caput XIII: De computandis orbibus qui corporibus inscribuntur, et circumscribuntur",
                canonical_id="Cap. XIII",
                order=14,
                anchor="mc-cap_13-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_14",
                rel_docsrc="mysterium_cosmographicum/cap_14",
                heading="Caput XIV: Primarius scopus libelli, et quod haec quinque corpora sint inter orbes, Astronomica probatio",
                canonical_id="Cap. XIV",
                order=15,
                anchor="mc-cap_14-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_15",
                rel_docsrc="mysterium_cosmographicum/cap_15",
                heading="Caput XV: Correctio distantiarum, et diversitas prosthaphaereseon",
                canonical_id="Cap. XV",
                order=16,
                anchor="mc-cap_15-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_16",
                rel_docsrc="mysterium_cosmographicum/cap_16",
                heading="Caput XVI — De Luna Peculiare Monitum, et De Materia Corporum",
                canonical_id="Cap. XVI",
                order=17,
                anchor="mc-cap_16-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_17",
                rel_docsrc="mysterium_cosmographicum/cap_17",
                heading="Caput XVII — Aliud De Mercurio Monitum",
                canonical_id="Cap. XVII",
                order=18,
                anchor="mc-cap_17-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_18",
                rel_docsrc="mysterium_cosmographicum/cap_18",
                heading="Caput XVIII — De Discordia Prosthaphaereseon et Astronomiae Subtilitate",
                canonical_id="Cap. XVIII",
                order=19,
                anchor="mc-cap_18-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_19",
                rel_docsrc="mysterium_cosmographicum/cap_19",
                heading="Caput XIX — De Singulorum in Specie Planetarum Residua Discordia",
                canonical_id="Cap. XIX",
                order=20,
                anchor="mc-cap_19-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_20",
                rel_docsrc="mysterium_cosmographicum/cap_20",
                heading="Caput XX — Quae Sit Proportio Motuum ad Orbes",
                canonical_id="Cap. XX",
                order=21,
                anchor="mc-cap_20-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_21",
                rel_docsrc="mysterium_cosmographicum/cap_21",
                heading="Caput XXI — Quid ex Defectu Colligendum",
                canonical_id="Cap. XXI",
                order=22,
                anchor="mc-cap_21-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_22",
                rel_docsrc="mysterium_cosmographicum/cap_22",
                heading="Caput XXII — Planeta Cur Super Aequantis Centro Aequaliter Moveatur",
                canonical_id="Cap. XXII",
                order=23,
                anchor="mc-cap_22-la",
            ),
            UnitSpec(
                unit_id="mysterium_cosmographicum/cap_23",
                rel_docsrc="mysterium_cosmographicum/cap_23",
                heading="Caput XXIII — De Initio et Fine Mundi Astronomico et Anno Platonico",
                canonical_id="Cap. XXIII",
                order=24,
                anchor="mc-cap_23-la",
            ),
        ),
    ),
}


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/kepler`` repository."""
    return Path(__file__).resolve().parents[3]


def _clone_record_with_blocks(
    rec: FolioRecord,
    *,
    unit: str,
    body_blocks: list[str],
    footnote_blocks: list[str],
    graphics: list[dict[str, Any]],
) -> FolioRecord:
    return FolioRecord(
        folio_id=rec.folio_id,
        rst_path=rec.rst_path,
        png_path=rec.png_path,
        notes_path=rec.notes_path,
        json_path=rec.json_path,
        page=rec.page,
        book=rec.book,
        section=rec.section,
        title=rec.title,
        language=rec.language,
        status=rec.status,
        unit=unit,
        kind=rec.kind,
        signature=rec.signature,
        frontmatter=dict(rec.frontmatter),
        body_blocks=body_blocks,
        footnote_blocks=footnote_blocks,
        graphics=list(graphics),
    )


def _split_folio_on_unit_breaks(
    rec: FolioRecord,
    edition_slug: str,
) -> list[tuple[str, FolioRecord]]:
    """Split a folio containing ``.. unit-break:: <sub_unit>`` directives into unit slices."""
    segments: list[tuple[str, list[str]]] = []
    current_unit = rec.unit
    current_blocks: list[str] = []

    for block in rec.body_blocks:
        match = _UNIT_BREAK_RE.match(block.strip())
        if match:
            segments.append((current_unit, current_blocks))
            target = match.group(1)
            current_unit = target if "/" in target else f"{edition_slug}/{target}"
            current_blocks = []
        else:
            current_blocks.append(block)
    segments.append((current_unit, current_blocks))

    if len(segments) == 1:
        return [(current_unit, rec)]

    # Assign each graphic to the segment whose body blocks reference its filename
    # (falling back to the first non-empty segment if unreferenced in split text).
    seg_graphics: list[list[dict[str, Any]]] = [[] for _ in segments]
    first_non_empty = next((i for i, (_, b) in enumerate(segments) if b), 0)
    for gfx in rec.graphics:
        fname = str(getattr(gfx, "file", ""))
        svg_name = str(getattr(gfx, "svg_file", ""))
        matched_idx = None
        for idx, (_, blocks) in enumerate(segments):
            joined = "\n".join(blocks)
            if (fname and fname in joined) or (svg_name and svg_name in joined):
                matched_idx = idx
                break
        seg_graphics[matched_idx if matched_idx is not None else first_non_empty].append(gfx)

    out: list[tuple[str, FolioRecord]] = []
    for idx, (unit_key, blocks) in enumerate(segments):
        if not blocks and idx == 0:
            continue
        is_last = idx == len(segments) - 1
        out.append(
            (
                unit_key,
                _clone_record_with_blocks(
                    rec,
                    unit=unit_key,
                    body_blocks=blocks,
                    footnote_blocks=rec.footnote_blocks if is_last else [],
                    graphics=seg_graphics[idx],
                ),
            )
        )
    return out


def collect_edition_folios(
    repo_root: Path,
    edition_slug: str,
) -> dict[str, list[FolioRecord]]:
    """Load vetted per-folio RST files for ``edition_slug`` grouped by target unit."""
    edition_dir = repo_root / "resources" / edition_slug
    folios_dir = edition_dir / "folios"
    smap = load_structure_map(edition_dir)
    smap_folios: dict[str, Any] = smap.get("folios", {}) if isinstance(smap, dict) else {}

    by_unit: dict[str, list[FolioRecord]] = {}
    for rst_path in sorted(folios_dir.glob("[0-9][0-9][0-9][0-9].rst")):
        fid = rst_path.stem
        entry = smap_folios.get(fid, {})
        rec = parse_folio_rst(rst_path, structure_entry=entry)
        for unit_key, slice_rec in _split_folio_on_unit_breaks(rec, edition_slug):
            if not unit_key:
                continue
            by_unit.setdefault(unit_key, []).append(slice_rec)
    return by_unit


def _inject_extra_anchors(rst_text: str, primary_anchor: str, extra_anchors: tuple[str, ...]) -> str:
    """Insert legacy compatibility anchors immediately above ``.. _<primary_anchor>:``."""
    if not extra_anchors:
        return rst_text
    target = f".. _{primary_anchor}:"
    if target not in rst_text:
        return rst_text
    prefix = "\n".join(f".. _{anc}:" for anc in extra_anchors)
    return rst_text.replace(target, f"{prefix}\n{target}", 1)


def update_notes_provenance(
    notes_path: Path,
    provenance_rst: str,
) -> bool:
    """Idempotently replace or append the GitHub Folio Audit Trail inside ``notes_path``."""
    block = f"{PROVENANCE_BEGIN}\n\n{provenance_rst.rstrip()}\n\n{PROVENANCE_END}\n"
    if not notes_path.is_file():
        return False

    existing = notes_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(PROVENANCE_BEGIN)}[\s\S]*?{re.escape(PROVENANCE_END)}\n?",
        re.MULTILINE,
    )
    if pattern.search(existing):
        updated = pattern.sub(block, existing, count=1)
    else:
        updated = existing.rstrip() + "\n\n" + block

    if updated != existing:
        notes_path.write_text(updated, encoding="utf-8")
        return True
    return False


def assemble_edition(
    edition_slug: str,
    *,
    repo_root: Path | None = None,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble all units and graphics for ``edition_slug`` from vetted per-folio sources."""
    if edition_slug not in EDITIONS:
        known = ", ".join(sorted(EDITIONS))
        raise KeyError(f"Unknown edition {edition_slug!r}; registered editions: {known}")

    root = (repo_root or default_repo_root()).resolve()
    spec = EDITIONS[edition_slug]
    edition_res_dir = root / "resources" / edition_slug
    docsrc_edition_dir = root / "docsrc" / spec.docsrc_subdir

    audit = audit_edition_structure(edition_res_dir)
    grouped = collect_edition_folios(root, edition_slug)

    units_report: list[dict[str, Any]] = []

    # Sync title-page ornament/graphics (e.g., 0023.g1.png) into edition root docsrc directory
    title_gfx_report: dict[str, list[str]] = {"copied": [], "missing_png": [], "missing_svg": []}
    if spec.title_folio_id:
        title_rst = edition_res_dir / "folios" / f"{spec.title_folio_id}.rst"
        if title_rst.is_file():
            smap = load_structure_map(edition_res_dir)
            entry = smap.get("folios", {}).get(spec.title_folio_id, {})
            title_rec = parse_folio_rst(title_rst, structure_entry=entry)
            if write:
                title_gfx_report = sync_unit_graphics([title_rec], docsrc_edition_dir)

    for unit_spec in spec.units:
        folios = grouped.get(unit_spec.unit_id, [])
        if not folios:
            raise ValueError(f"No vetted folios found for unit {unit_spec.unit_id!r}")

        compiled_rst = assemble_unit_folios(
            folios,
            edition_slug=spec.edition_slug,
            heading=unit_spec.heading,
            canonical_id=unit_spec.canonical_id,
            order=unit_spec.order,
            track_type=unit_spec.track_type,
            rst_class=unit_spec.rst_class,
            anchor=unit_spec.anchor,
            skip_leading_headings=unit_spec.skip_leading_headings,
        )
        compiled_rst = _inject_extra_anchors(
            compiled_rst,
            unit_spec.anchor,
            unit_spec.extra_anchors,
        )

        unit_dir = root / "docsrc" / unit_spec.rel_docsrc
        track_path = unit_dir / unit_spec.track_filename
        notes_path = unit_dir / "notes.rst"

        provenance_rst = render_provenance_table(
            folios,
            repo_root=root,
            gh_org=GH_ORG,
            gh_repo=GH_REPO,
            gh_branch=GH_BRANCH,
            unit_rel_docsrc=unit_spec.rel_docsrc,
        )

        gfx_report: dict[str, list[str]] = {"copied": [], "missing_png": [], "missing_svg": []}
        notes_updated = False
        if write:
            unit_dir.mkdir(parents=True, exist_ok=True)
            track_path.write_text(compiled_rst, encoding="utf-8")
            gfx_report = sync_unit_graphics(folios, unit_dir)
            notes_updated = update_notes_provenance(notes_path, provenance_rst)

        units_report.append(
            {
                "unit_id": unit_spec.unit_id,
                "track_path": str(track_path.relative_to(root)),
                "folio_ids": [f.folio_id for f in folios],
                "graphics": gfx_report,
                "notes_updated": notes_updated,
            }
        )

    return {
        "edition": edition_slug,
        "audit": audit,
        "title_graphics": title_gfx_report,
        "units": units_report,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.kepler.assemble``."""
    parser = argparse.ArgumentParser(
        prog="geometor.kepler.assemble",
        description="Compile vetted per-folio transcriptions into de-paginated GEOMETOR Kepler codex units.",
    )
    parser.add_argument(
        "--edition",
        default="strena_sexangula",
        choices=sorted(EDITIONS),
        help="Edition slug to assemble (default: strena_sexangula).",
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Path to the geometor/kepler repository root.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Run structural audit and dry-run assembly without writing files.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON output.",
    )
    args = parser.parse_args(argv)

    result = assemble_edition(
        args.edition,
        repo_root=args.repo,
        write=not args.check,
    )

    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        audit = result["audit"]
        mode = "CHECK" if args.check else "ASSEMBLED"
        print(
            f"[{mode}] {result['edition']}: "
            f"{audit['content_folios']}/{audit['total_scans']} content folios, "
            f"graphics={audit['total_graphics']}, audit_ok={audit['ok']}"
        )
        for u in result["units"]:
            fids = ",".join(u["folio_ids"])
            copied = len(u["graphics"]["copied"])
            print(f"  - {u['unit_id']} ({fids}) -> {u['track_path']} [synced {copied} graphic files]")

    return 0 if result["audit"]["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
