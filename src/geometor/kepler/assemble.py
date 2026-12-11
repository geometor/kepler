"""Folio-to-codex deterministic assembly pipeline for GEOMETOR Kepler.

Compiles 100% of ``docsrc/<edition>/`` strictly from vetted per-folio transcriptions
(``resources/<edition>/folios/``), resource tracks (``en/``, ``summary/``, ``notes/``,
``apparatus/``), and ``resources/<edition>/structure_map.json`` metadata, synchronizing
cropped archival woodcuts (``.g<k>.png``) and calibrated ``.euclid-graphic`` vectorizations
(``.g<k>.svg``), and injecting compact GitHub archival provenance colophons into unit
``notes.rst`` files.

Usage::

    python -m geometor.kepler.assemble --edition strena_sexangula
    python -m geometor.kepler.assemble --edition strena_sexangula --check
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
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
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
        strip_superseded_png_pictures,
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
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
        strip_superseded_png_pictures,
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
    folio_order: tuple[str, ...] = ()
    track_filename: str = "la.rst"
    track_type: str = "la"
    rst_class: str = "latin-source"
    skip_leading_headings: bool = True
    subtitle: str = ""


@dataclass(frozen=True)
class EditionSpec:
    """Configuration for a Kepler book edition compiled from vetted per-folio assets."""

    edition_slug: str
    docsrc_subdir: str
    title_folio_id: str = ""
    units: tuple[UnitSpec, ...] = field(default_factory=tuple)


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/kepler`` repository."""
    return Path(__file__).resolve().parents[3]


def _load_edition_spec(repo_root: Path, edition_slug: str) -> EditionSpec:
    """Load an :class:`EditionSpec` declaratively from ``resources/<edition_slug>/structure_map.json``."""
    smap_path = repo_root / "resources" / edition_slug / "structure_map.json"
    if not smap_path.is_file():
        raise KeyError(f"Missing structure_map.json for edition {edition_slug!r}: {smap_path}")
    smap = json.loads(smap_path.read_text(encoding="utf-8"))
    raw_units = smap.get("units", [])
    units = tuple(
        UnitSpec(
            unit_id=str(item["unit_id"]),
            rel_docsrc=str(item["rel_docsrc"]),
            heading=str(item["heading"]),
            subtitle=str(item.get("subtitle", "")),
            canonical_id=str(item["canonical_id"]),
            order=int(item["order"]),
            anchor=str(item["anchor"]),
            extra_anchors=tuple(item.get("extra_anchors") or ()),
            folio_order=tuple(item.get("folio_order") or ()),
            track_filename=str(item.get("track_filename", "la.rst")),
            track_type=str(item.get("track_type", "la")),
            rst_class=str(item.get("rst_class", "latin-source")),
            skip_leading_headings=bool(item.get("skip_leading_headings", True)),
        )
        for item in raw_units
    )
    return EditionSpec(
        edition_slug=edition_slug,
        docsrc_subdir=str(smap.get("docsrc_subdir", edition_slug)),
        title_folio_id=str(smap.get("title_folio_id", "")),
        units=units,
    )


def _load_all_editions(repo_root: Path) -> dict[str, EditionSpec]:
    """Load all Kepler editions whose ``structure_map.json`` declares ``units``."""
    res_root = repo_root / "resources"
    loaded: dict[str, EditionSpec] = {}
    if not res_root.is_dir():
        return loaded
    for smap_path in sorted(res_root.glob("*/structure_map.json")):
        smap = json.loads(smap_path.read_text(encoding="utf-8"))
        if smap.get("units"):
            slug = smap_path.parent.name
            loaded[slug] = _load_edition_spec(repo_root, slug)
    return loaded


EDITIONS: dict[str, EditionSpec] = _load_all_editions(default_repo_root())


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

    seg_footnotes: list[list[str]] = [[] for _ in segments]
    last_non_empty = next(
        (i for i in range(len(segments) - 1, -1, -1) if segments[i][1]),
        len(segments) - 1,
    )
    fn_label_re = re.compile(r"^\.\.\s+\[(#[^\]]+|\d+)\]")
    for fn_block in rec.footnote_blocks:
        m = fn_label_re.match(fn_block.strip())
        matched_idx = None
        if m:
            ref_token = f"[{m.group(1)}]_"
            for idx, (_, blocks) in enumerate(segments):
                if ref_token in "\n".join(blocks):
                    matched_idx = idx
                    break
        seg_footnotes[matched_idx if matched_idx is not None else last_non_empty].append(fn_block)

    out: list[tuple[str, FolioRecord]] = []
    for idx, (unit_key, blocks) in enumerate(segments):
        if not blocks and idx == 0:
            continue
        out.append(
            (
                unit_key,
                _clone_record_with_blocks(
                    rec,
                    unit=unit_key,
                    body_blocks=blocks,
                    footnote_blocks=seg_footnotes[idx],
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


def _render_updated_notes(existing: str, provenance_rst: str) -> str:
    """Return ``existing`` with the fenced archival provenance colophon replaced or appended."""
    block = f"{PROVENANCE_BEGIN}\n\n{provenance_rst.rstrip()}\n\n{PROVENANCE_END}\n"
    fenced_pattern = re.compile(
        rf"{re.escape(PROVENANCE_BEGIN)}[\s\S]*?{re.escape(PROVENANCE_END)}\n?",
        re.MULTILINE,
    )
    if fenced_pattern.search(existing):
        return fenced_pattern.sub(block, existing, count=1)

    open_pattern = re.compile(
        rf"{re.escape(PROVENANCE_BEGIN)}[\s\S]*\Z",
        re.MULTILINE,
    )
    if open_pattern.search(existing):
        return open_pattern.sub(block, existing, count=1)

    return existing.rstrip() + "\n\n" + block


def _ensure_archival_plate_class(rst_text: str, inverted_files: set[str]) -> str:
    """Add ``:class: archival-plate`` onto curated inverted ``.. picture::`` directives."""
    if not inverted_files:
        return rst_text
    lines = rst_text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(\s*)\.\.\s+picture::\s+(\S+)\s*$", line)
        if m and Path(m.group(2)).name in inverted_files:
            indent = m.group(1)
            opt_indent = indent + "   "
            out.append(line)
            i += 1
            opts: list[str] = []
            seen_class = False
            while i < len(lines) and lines[i].startswith(opt_indent) and lines[i].strip():
                cur = lines[i]
                if cur.strip().startswith(":class:"):
                    if not seen_class:
                        if "archival-plate" not in cur:
                            cur = f"{cur} archival-plate"
                        opts.append(cur)
                        seen_class = True
                else:
                    opts.append(cur)
                i += 1
            if not seen_class:
                opts.append(f"{opt_indent}:class: archival-plate")
            out.extend(opts)
            continue
        out.append(line)
        i += 1
    return "\n".join(out) + ("\n" if rst_text.endswith("\n") else "")


def _sync_target(
    target: Path,
    expected: str,
    *,
    root: Path,
    write: bool,
    diffs: list[str],
) -> bool:
    """Write ``expected`` when ``write=True`` or record drift in ``diffs`` when ``write=False``."""
    existing = target.read_text(encoding="utf-8") if target.is_file() else None
    changed = existing != expected
    if write and changed:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(expected, encoding="utf-8")
    elif not write and changed:
        diffs.append(target.relative_to(root).as_posix())
    return changed


def assemble_edition(
    edition_slug: str,
    *,
    repo_root: Path | None = None,
    write: bool = True,
) -> dict[str, Any]:
    """Deterministically compile 100% of ``docsrc/<edition>/`` from resource roots."""
    root = (repo_root or default_repo_root()).resolve()
    edition_res_dir = root / "resources" / edition_slug
    if (edition_res_dir / "structure_map.json").is_file():
        spec = _load_edition_spec(root, edition_slug)
    elif edition_slug in EDITIONS:
        spec = EDITIONS[edition_slug]
    else:
        known = ", ".join(sorted(EDITIONS))
        raise KeyError(f"Unknown edition {edition_slug!r}; registered editions: {known}")

    docsrc_edition_dir = root / "docsrc" / spec.docsrc_subdir
    audit = audit_edition_structure(edition_res_dir)
    grouped = collect_edition_folios(root, edition_slug)

    units_report: list[dict[str, Any]] = []
    diffs: list[str] = []

    # 1. Compile edition/part apparatus containers purely from resources/<edition>/apparatus/
    apparatus_dir = edition_res_dir / "apparatus"
    if apparatus_dir.is_dir():
        for app_src in sorted(apparatus_dir.rglob("*.rst")):
            rel_app = app_src.relative_to(apparatus_dir)
            app_txt = app_src.read_text(encoding="utf-8")
            if rel_app.as_posix() == "title-la.rst" and ".. folio::" in app_txt:
                app_txt = migrate_inline_folios_to_frontmatter(
                    app_txt,
                    edition_slug=spec.edition_slug,
                )
            _sync_target(
                docsrc_edition_dir / rel_app,
                app_txt,
                root=root,
                write=write,
                diffs=diffs,
            )

    # 2. Sync title-page ornament/graphics (e.g., 0023.g1.png) into edition root docsrc directory
    title_gfx_report: dict[str, list[str]] = {"copied": [], "missing_png": [], "missing_svg": []}
    if spec.title_folio_id:
        title_rst = edition_res_dir / "folios" / f"{spec.title_folio_id}.rst"
        if title_rst.is_file():
            smap = load_structure_map(edition_res_dir)
            entry = smap.get("folios", {}).get(spec.title_folio_id, {})
            title_rec = parse_folio_rst(title_rst, structure_entry=entry)
            if write:
                title_gfx_report = sync_unit_graphics(
                    [title_rec],
                    docsrc_edition_dir,
                    invert_art_pngs=True,
                    prune_superseded_pngs=True,
                )

    en_dir = edition_res_dir / "en"
    sum_dir = edition_res_dir / "summary"
    notes_dir = edition_res_dir / "notes"

    # 3. Compile all unit tracks (Latin, English, Summary, Notes) + graphics strictly from resources
    for unit_spec in spec.units:
        folios = list(grouped.get(unit_spec.unit_id, []))
        if not folios:
            raise ValueError(f"No vetted folios found for unit {unit_spec.unit_id!r}")
        if unit_spec.folio_order:
            rank = {fid: idx for idx, fid in enumerate(unit_spec.folio_order)}
            folios.sort(key=lambda r: (rank.get(r.folio_id, len(rank)), r.folio_id))

        inverted_art_files = {
            g.file for f in folios for g in f.graphics if g.publish_png and g.invert_png
        }

        compiled_rst = assemble_unit_folios(
            folios,
            edition_slug=spec.edition_slug,
            heading=unit_spec.heading,
            subtitle=unit_spec.subtitle,
            canonical_id=unit_spec.canonical_id,
            order=unit_spec.order,
            track_type=unit_spec.track_type,
            rst_class=unit_spec.rst_class,
            anchor=unit_spec.anchor,
            skip_leading_headings=unit_spec.skip_leading_headings,
        )
        compiled_rst = _ensure_archival_plate_class(compiled_rst, inverted_art_files)
        compiled_rst = _inject_extra_anchors(
            compiled_rst,
            unit_spec.anchor,
            unit_spec.extra_anchors,
        )

        unit_dir = root / "docsrc" / unit_spec.rel_docsrc
        rel_key = "__".join(Path(unit_spec.rel_docsrc).relative_to(spec.docsrc_subdir).parts)
        track_path = unit_dir / unit_spec.track_filename
        en_path = unit_dir / "index.rst"
        sum_path = unit_dir / "summary.rst"
        notes_path = unit_dir / "notes.rst"

        _sync_target(track_path, compiled_rst, root=root, write=write, diffs=diffs)

        en_res = en_dir / f"{rel_key}.rst"
        if en_res.is_file():
            en_raw = en_res.read_text(encoding="utf-8")
            en_expected = strip_superseded_png_pictures(en_raw, folios)
            en_expected = _ensure_archival_plate_class(en_expected, inverted_art_files)
            en_expected = migrate_inline_folios_to_frontmatter(
                en_expected,
                edition_slug=spec.edition_slug,
                explicit_folios=[f"{spec.edition_slug}:{f.folio_id}" for f in folios],
            )
            _sync_target(en_path, en_expected, root=root, write=write, diffs=diffs)

        sum_res = sum_dir / f"{rel_key}.rst"
        if sum_res.is_file():
            _sync_target(
                sum_path,
                sum_res.read_text(encoding="utf-8"),
                root=root,
                write=write,
                diffs=diffs,
            )

        provenance_rst = render_provenance_colophon(
            folios,
            repo_root=root,
            gh_org=GH_ORG,
            gh_repo=GH_REPO,
            gh_branch=GH_BRANCH,
            unit_rel_docsrc=unit_spec.rel_docsrc,
        )
        notes_res = notes_dir / f"{rel_key}.rst"
        notes_updated = False
        if notes_res.is_file():
            notes_expected = _render_updated_notes(
                notes_res.read_text(encoding="utf-8"),
                provenance_rst,
            )
            notes_updated = _sync_target(
                notes_path,
                notes_expected,
                root=root,
                write=write,
                diffs=diffs,
            )

        gfx_report: dict[str, list[str]] = {"copied": [], "missing_png": [], "missing_svg": []}
        if write:
            gfx_report = sync_unit_graphics(
                folios,
                unit_dir,
                invert_art_pngs=True,
                prune_superseded_pngs=True,
            )

        # Also sync cross-folio referenced SVGs (e.g., 0034.g1.svg on prop_28/prop_29)
        ref_svgs = sorted(
            {
                m.group(1)
                for txt_blob in (compiled_rst, en_res.read_text(encoding="utf-8") if en_res.is_file() else "")
                for m in re.finditer(r"^\s*\.\.\s+picture::\s+(\d{4}\.g\d+\.svg)\s*$", txt_blob, re.M)
            }
        )
        for svg_name in ref_svgs:
            dst_svg = unit_dir / svg_name
            src_svg = edition_res_dir / "folios" / svg_name
            if not src_svg.is_file():
                if svg_name not in gfx_report["missing_svg"]:
                    gfx_report["missing_svg"].append(svg_name)
                continue
            if write and (
                not dst_svg.is_file()
                or dst_svg.read_bytes() != src_svg.read_bytes()
            ):
                dst_svg.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_svg, dst_svg)
                if svg_name not in gfx_report["copied"]:
                    gfx_report["copied"].append(svg_name)

        units_report.append(
            {
                "unit_id": unit_spec.unit_id,
                "track_path": str(track_path.relative_to(root)),
                "folio_ids": [f.folio_id for f in folios],
                "graphics": gfx_report,
                "notes_updated": notes_updated,
            }
        )

    audit_ok = bool(audit.get("ok"))
    return {
        "edition": edition_slug,
        "audit": audit,
        "audit_ok": audit_ok,
        "diffs": diffs,
        "ok": audit_ok and not diffs,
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
        choices=sorted(EDITIONS) if EDITIONS else None,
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
            f"graphics={audit['total_graphics']}, audit_ok={audit['ok']}, diffs={len(result['diffs'])}"
        )
        for u in result["units"]:
            fids = ",".join(u["folio_ids"])
            copied = len(u["graphics"]["copied"])
            print(f"  - {u['unit_id']} ({fids}) -> {u['track_path']} [synced {copied} graphic files]")

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
