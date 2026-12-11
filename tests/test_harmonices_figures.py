"""Tests for exact symbolic Book I SVGs and folio manifests in Harmonices Mundi."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.kepler.harmonices_figures import FOLIO_CROPS, SVG_BUILDERS

REPO_ROOT = Path(__file__).resolve().parents[1]
FOLIOS_DIR = REPO_ROOT / "resources" / "harmonices_mundi" / "folios"
EXPECTED_LAYERS = ("graphics", "highlights", "elements", "points", "labels")


def test_all_book_i_svgs_exist_and_follow_standards() -> None:
    """Every registered Book I diagram parses cleanly as a 5-layer .euclid-graphic SVG."""
    assert len(FOLIO_CROPS) == 22
    assert len(SVG_BUILDERS) == 22

    for spec in FOLIO_CROPS:
        svg_path = FOLIOS_DIR / spec.svg_file
        crop_path = FOLIOS_DIR / f"{spec.folio_id}.{spec.graphic_id}.png"
        assert svg_path.is_file(), f"Missing SVG {svg_path}"
        assert crop_path.is_file(), f"Missing crop {crop_path}"

        raw = svg_path.read_text(encoding="utf-8")
        assert "<script" not in raw.lower(), f"Forbidden <script> tag in {svg_path.name}"
        assert "<style>" in raw, f"Missing embedded <style> in {svg_path.name}"
        assert "data-ref=" in raw, f"Missing data-ref attributes in {svg_path.name}"

        root = ET.fromstring(raw)
        layer_ids = [
            g.attrib.get("data-layer")
            for g in root.findall("{http://www.w3.org/2000/svg}g")
            if "data-layer" in g.attrib
        ]
        assert tuple(layer_ids) == EXPECTED_LAYERS, (
            f"Unexpected layer order in {svg_path.name}: {layer_ids}"
        )


def test_book_i_folio_json_disables_routine_png_publishing() -> None:
    """Folio JSON manifests mark calibrated Book I vector diagrams as publish_png=False."""
    by_folio: dict[str, list[str]] = {}
    for spec in FOLIO_CROPS:
        by_folio.setdefault(spec.folio_id, []).append(spec.graphic_id)

    for fid, gids in by_folio.items():
        manifest_path = FOLIOS_DIR / f"{fid}.json"
        assert manifest_path.is_file(), f"Missing manifest {manifest_path}"
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        graphics = data.get("graphics") or []
        assert [g["id"] for g in graphics] == gids
        for entry in graphics:
            assert entry["publish_png"] is False
            assert (FOLIOS_DIR / entry["svg_file"]).is_file()
