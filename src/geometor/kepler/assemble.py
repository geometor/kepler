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
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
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
        render_provenance_table,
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
    "harmonices_mundi": EditionSpec(
        edition_slug="harmonices_mundi",
        docsrc_subdir="harmonices_mundi",
        title_folio_id="0011",
        units=(
            UnitSpec(
                unit_id='harmonices_mundi/dedicatio',
                rel_docsrc='harmonices_mundi/dedicatio',
                heading='Epistola Dedicatoria — Serenissimo Potentissimoque Principi Iacobo (1619)',
                canonical_id='Dedicatio',
                order=0,
                anchor='hm-dedicatio-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prooemium',
                rel_docsrc='harmonices_mundi/liber_i/prooemium',
                heading='Prooemium',
                canonical_id='I.Prooemium',
                order=1,
                anchor='hm-liber-i-prooemium-la',
                extra_anchors=('unit-3-harmonices-liber-i-la',),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_01',
                rel_docsrc='harmonices_mundi/liber_i/def_01',
                heading='Definitio I — De Figura Plana Regulari',
                canonical_id='I.Def. I',
                order=2,
                anchor='hm-liber-i-def_01-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_02',
                rel_docsrc='harmonices_mundi/liber_i/def_02',
                heading='Definitio II — Figurae Primae ac Radicales, et Auctae seu Stellae',
                canonical_id='I.Def. II',
                order=3,
                anchor='hm-liber-i-def_02-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_03',
                rel_docsrc='harmonices_mundi/liber_i/def_03',
                heading='Definitio III — Figurae Semiregulares',
                canonical_id='I.Def. III',
                order=4,
                anchor='hm-liber-i-def_03-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_04',
                rel_docsrc='harmonices_mundi/liber_i/prop_04',
                heading='Propositio IV — Inscriptio in Unum Circulum',
                canonical_id='I.Prop. IV',
                order=5,
                anchor='hm-liber-i-prop_04-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_05',
                rel_docsrc='harmonices_mundi/liber_i/def_05',
                heading='Definitio V — Describere Figuram',
                canonical_id='I.Def. V',
                order=6,
                anchor='hm-liber-i-def_05-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_06',
                rel_docsrc='harmonices_mundi/liber_i/def_06',
                heading='Definitio VI — Inscribere Figuram Circulo',
                canonical_id='I.Def. VI',
                order=7,
                anchor='hm-liber-i-def_06-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_07',
                rel_docsrc='harmonices_mundi/liber_i/def_07',
                heading='Definitio VII — Quid sit Scire in Geometricis',
                canonical_id='I.Def. VII',
                order=8,
                anchor='hm-liber-i-def_07-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_08',
                rel_docsrc='harmonices_mundi/liber_i/def_08',
                heading='Definitio VIII — Quid sit Scibile (γνώριμον)',
                canonical_id='I.Def. VIII',
                order=9,
                anchor='hm-liber-i-def_01_25-la',
                extra_anchors=('hm-liber-i-def_08-la',),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_09',
                rel_docsrc='harmonices_mundi/liber_i/def_09',
                heading='Definitio IX — Demonstratio (Πόριμα)',
                canonical_id='I.Def. IX',
                order=10,
                anchor='hm-liber-i-def_09-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_10',
                rel_docsrc='harmonices_mundi/liber_i/def_10',
                heading='Definitio X — Propria Demonstratio',
                canonical_id='I.Def. X',
                order=11,
                anchor='hm-liber-i-def_10-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_11',
                rel_docsrc='harmonices_mundi/liber_i/def_11',
                heading='Definitio XI — Impropria Demonstratio',
                canonical_id='I.Def. XI',
                order=12,
                anchor='hm-liber-i-def_11-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_12',
                rel_docsrc='harmonices_mundi/liber_i/def_12',
                heading='Definitio XII — Primus Scientiae Gradus',
                canonical_id='I.Def. XII',
                order=13,
                anchor='hm-liber-i-def_12-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_13',
                rel_docsrc='harmonices_mundi/liber_i/def_13',
                heading='Definitio XIII — Secundus Gradus (Effabilis Longitudine, ῥητὴ μήκει)',
                canonical_id='I.Def. XIII',
                order=14,
                anchor='hm-liber-i-def_13-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_14',
                rel_docsrc='harmonices_mundi/liber_i/def_14',
                heading='Definitio XIV — Tertius Gradus (Effabilis Potentia, ῥητὴ δυνάμει)',
                canonical_id='I.Def. XIV',
                order=15,
                anchor='hm-liber-i-def_14-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_15',
                rel_docsrc='harmonices_mundi/liber_i/def_15',
                heading='Definitio XV — Quartus Gradus (Mese, μέση)',
                canonical_id='I.Def. XV',
                order=16,
                anchor='hm-liber-i-def_15-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_16',
                rel_docsrc='harmonices_mundi/liber_i/def_16',
                heading='Definitio XVI — Copulatio Linearum Binarum',
                canonical_id='I.Def. XVI',
                order=17,
                anchor='hm-liber-i-def_16-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_17',
                rel_docsrc='harmonices_mundi/liber_i/def_17',
                heading='Definitio XVII — Quintus Gradus',
                canonical_id='I.Def. XVII',
                order=18,
                anchor='hm-liber-i-def_17-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_18',
                rel_docsrc='harmonices_mundi/liber_i/def_18',
                heading='Definitio XVIII — Sextus Gradus',
                canonical_id='I.Def. XVIII',
                order=19,
                anchor='hm-liber-i-def_18-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_19',
                rel_docsrc='harmonices_mundi/liber_i/def_19',
                heading='Definitio XIX — Septimus Gradus',
                canonical_id='I.Def. XIX',
                order=20,
                anchor='hm-liber-i-def_19-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_20',
                rel_docsrc='harmonices_mundi/liber_i/def_20',
                heading='Definitio XX — Octavus Gradus (Ex Compositione & Abstractione)',
                canonical_id='I.Def. XX',
                order=21,
                anchor='hm-liber-i-def_20-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_21',
                rel_docsrc='harmonices_mundi/liber_i/prop_21',
                heading='Propositio XXI — De Duabus Longitudine Commensurabilibus',
                canonical_id='I.Prop. XXI',
                order=22,
                anchor='hm-liber-i-prop_21-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_22',
                rel_docsrc='harmonices_mundi/liber_i/def_22',
                heading='Definitio XXII — Binominis, Apotome, Bimediales & Meses Apotomae',
                canonical_id='I.Def. XXII',
                order=23,
                anchor='hm-liber-i-def_22-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_23',
                rel_docsrc='harmonices_mundi/liber_i/prop_23',
                heading='Propositio XXIII — Exclusio Bigarum Inutilium',
                canonical_id='I.Prop. XXIII',
                order=24,
                anchor='hm-liber-i-prop_23-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_24',
                rel_docsrc='harmonices_mundi/liber_i/prop_24',
                heading='Propositio XXIV — Reductio Primae Bigae ad Binominem & Apotomen',
                canonical_id='I.Prop. XXIV',
                order=25,
                anchor='hm-liber-i-prop_24-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_25',
                rel_docsrc='harmonices_mundi/liber_i/def_25',
                heading='Definitio XXV — Mizon, Elasson & Origines Duodecim Specierum Euclidearum',
                canonical_id='I.Def. XXV',
                order=26,
                anchor='hm-liber-i-def_25-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/def_26',
                rel_docsrc='harmonices_mundi/liber_i/def_26',
                heading='Definitio XXVI & Comparatio — Sectio Proportionalis seu Divina',
                canonical_id='I.Def. XXVI',
                order=27,
                anchor='hm-liber-i-def_26-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_27',
                rel_docsrc='harmonices_mundi/liber_i/prop_27',
                heading='Propositio XXVII — De Parte Maiore Lineae Effabilis Proportionaliter Sectae',
                canonical_id='I.Prop. XXVII',
                order=28,
                anchor='hm-liber-i-prop_27-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_28',
                rel_docsrc='harmonices_mundi/liber_i/prop_28',
                heading='Propositio XXVIII — De Parte Minore ut Apotome Primae Speciei',
                canonical_id='I.Prop. XXVIII',
                order=29,
                anchor='hm-liber-i-prop_28-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_29',
                rel_docsrc='harmonices_mundi/liber_i/prop_29',
                heading='Propositio XXIX — De Sectione Divina Mizonis in Elementa Sua',
                canonical_id='I.Prop. XXIX',
                order=30,
                anchor='hm-liber-i-prop_29-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_30',
                rel_docsrc='harmonices_mundi/liber_i/prop_30',
                heading='Propositio XXX — Numeri Primi Singulas Figurarum Classes Gignunt',
                canonical_id='I.Prop. XXX',
                order=31,
                anchor='hm-liber-i-prop_30-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_31',
                rel_docsrc='harmonices_mundi/liber_i/prop_31',
                heading='Propositio XXXI — Classes ex Duorum Primorum Multiplicibus',
                canonical_id='I.Prop. XXXI',
                order=32,
                anchor='hm-liber-i-prop_31-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_32',
                rel_docsrc='harmonices_mundi/liber_i/prop_32',
                heading='Propositio XXXII — Classes ex Quadratis Primorum Numerorum',
                canonical_id='I.Prop. XXXII',
                order=33,
                anchor='hm-liber-i-prop_32-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_33',
                rel_docsrc='harmonices_mundi/liber_i/prop_33',
                heading='Propositio XXXIII — De Mensura Anguli Figurae Regularis',
                canonical_id='I.Prop. XXXIII',
                order=34,
                anchor='hm-liber-i-prop_33-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_34',
                rel_docsrc='harmonices_mundi/liber_i/prop_34',
                heading='Propositio XXXIV — Bisectio Circuli per Diametrum',
                canonical_id='I.Prop. XXXIV',
                order=35,
                anchor='hm-liber-i-prop_34-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_35',
                rel_docsrc='harmonices_mundi/liber_i/prop_35',
                heading='Propositio XXXV — De Latere & Area Tetragoni',
                canonical_id='I.Prop. XXXV',
                order=36,
                anchor='hm-liber-i-prop_35-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_36',
                rel_docsrc='harmonices_mundi/liber_i/prop_36',
                heading='Propositio XXXVI — De Latere Octogoni & Stellae Octogonicae',
                canonical_id='I.Prop. XXXVI',
                order=37,
                anchor='hm-liber-i-prop_36-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_37',
                rel_docsrc='harmonices_mundi/liber_i/prop_37',
                heading='Propositio XXXVII — De Hekkaedecagono & Figuris Duplicatis',
                canonical_id='I.Prop. XXXVII',
                order=38,
                anchor='hm-liber-i-prop_37-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_38',
                rel_docsrc='harmonices_mundi/liber_i/prop_38',
                heading='Propositio XXXVIII — De Trigono & Hexagono',
                canonical_id='I.Prop. XXXVIII',
                order=39,
                anchor='hm-liber-i-prop_38-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_39',
                rel_docsrc='harmonices_mundi/liber_i/prop_39',
                heading='Propositio XXXIX — De Dodecagono & Stella Dodecagonica',
                canonical_id='I.Prop. XXXIX',
                order=40,
                anchor='hm-liber-i-prop_39-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_40',
                rel_docsrc='harmonices_mundi/liber_i/prop_40',
                heading='Propositio XL — De Figura Viginti Quatuor Laterum',
                canonical_id='I.Prop. XL',
                order=41,
                anchor='hm-liber-i-prop_40-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_41',
                rel_docsrc='harmonices_mundi/liber_i/prop_41',
                heading='Propositio XLI — De Decagono & Stella Decagonica',
                canonical_id='I.Prop. XLI',
                order=42,
                anchor='hm-liber-i-prop_41-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_42',
                rel_docsrc='harmonices_mundi/liber_i/prop_42',
                heading='Propositio XLII — De Pentagono & Stella Pentagonica',
                canonical_id='I.Prop. XLII',
                order=43,
                anchor='hm-liber-i-prop_42-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_43',
                rel_docsrc='harmonices_mundi/liber_i/prop_43',
                heading='Propositio XLIII — De Planis Decagoni & Pentagoni, ac de Icosigono',
                canonical_id='I.Prop. XLIII',
                order=44,
                anchor='hm-liber-i-prop_43-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_44',
                rel_docsrc='harmonices_mundi/liber_i/prop_44',
                heading='Propositio XLIV — De Pentekaedecagono & Figuris Heterogeneis',
                canonical_id='I.Prop. XLIV',
                order=45,
                anchor='hm-liber-i-prop_44-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_45',
                rel_docsrc='harmonices_mundi/liber_i/prop_45',
                heading='Propositio XLV — De Septangulo aliisque Figuris Inscibilibus',
                canonical_id='I.Prop. XLV',
                order=46,
                anchor='hm-liber-i-prop_45-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_46',
                rel_docsrc='harmonices_mundi/liber_i/prop_46',
                heading='Propositio XLVI — De Impossibilitate Trisectionis Arcus Geometricae',
                canonical_id='I.Prop. XLVI',
                order=47,
                anchor='hm-liber-i-prop_46-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_47',
                rel_docsrc='harmonices_mundi/liber_i/prop_47',
                heading='Propositio XLVII — De Nonangulo & Figuris Imparibus Inscibilibus',
                canonical_id='I.Prop. XLVII',
                order=48,
                anchor='hm-liber-i-prop_47-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/cor_48',
                rel_docsrc='harmonices_mundi/liber_i/cor_48',
                heading='Corollarium XLVIII — Quatuor Classes Figurarum Scibilium',
                canonical_id='I.Cor. XLVIII',
                order=49,
                anchor='hm-liber-i-cor_48-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/prop_49',
                rel_docsrc='harmonices_mundi/liber_i/prop_49',
                heading='Propositio XLIX — De Duobus Generibus Demonstrationum (12 & 20)',
                canonical_id='I.Prop. XLIX',
                order=50,
                anchor='hm-liber-i-prop_49-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_i/comparatio_50',
                rel_docsrc='harmonices_mundi/liber_i/comparatio_50',
                heading='Propositio L — Comparatio Figurarum seu Divisionum Circuli (Finis Libri I)',
                canonical_id='I.Prop. L',
                order=51,
                anchor='hm-liber-i-comparatio_50-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/definitiones',
                rel_docsrc='harmonices_mundi/liber_ii/definitiones',
                heading='Prooemium et Definitiones — De Congruentia Figurarum Harmonicarum',
                canonical_id='II.Def.',
                order=1,
                anchor='hm-liber-ii-def-la',
                extra_anchors=('unit-4-harmonices-liber-ii-la',),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_14',
                rel_docsrc='harmonices_mundi/liber_ii/prop_14',
                heading='Propositio XIV — Angulorum Planorum Non Pauciores Quam Terni in Plano Congruunt',
                canonical_id='II.Prop. XIV',
                order=2,
                anchor='hm-liber-ii-prop_14-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_15',
                rel_docsrc='harmonices_mundi/liber_ii/prop_15',
                heading='Propositio XV — Non Pauciores Quam Terni ad Solidum Angulum Assurgunt',
                canonical_id='II.Prop. XV',
                order=3,
                anchor='hm-liber-ii-prop_15-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_16',
                rel_docsrc='harmonices_mundi/liber_ii/prop_16',
                heading='Propositio XVI — Summa Angulorum in Plano 4 Recti, in Solido Minor',
                canonical_id='II.Prop. XVI',
                order=4,
                anchor='hm-liber-ii-prop_16-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_17',
                rel_docsrc='harmonices_mundi/liber_ii/prop_17',
                heading='Propositio XVII — Figura Imparilatera Duarum Specierum',
                canonical_id='II.Prop. XVII',
                order=5,
                anchor='hm-liber-ii-prop_17-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_18',
                rel_docsrc='harmonices_mundi/liber_ii/prop_18',
                heading='Propositio XVIII — Tria Sola Plana Uniformia Ex Una Specie',
                canonical_id='II.Prop. XVIII',
                order=6,
                anchor='hm-liber-ii-prop_18-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_19',
                rel_docsrc='harmonices_mundi/liber_ii/prop_19',
                heading='Propositio XIX — Sex Modi Impletionis Plani Ex Duabus Speciebus',
                canonical_id='II.Prop. XIX',
                order=7,
                anchor='hm-liber-ii-prop_01_20-la',
                extra_anchors=('hm-liber-ii-prop_19-la',),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_20',
                rel_docsrc='harmonices_mundi/liber_ii/prop_20',
                heading='Propositio XX — Quatuor Casus Trium Specierum & Tabulae Cc–Nn',
                canonical_id='II.Prop. XX',
                order=8,
                anchor='hm-liber-ii-prop_20-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/figura_aa',
                rel_docsrc='harmonices_mundi/liber_ii/figura_aa',
                heading='Figura Aa — De Congruentia Pentagoni, Decagoni et Stellae Quinquangulae',
                canonical_id='II.Figura Aa',
                order=9,
                anchor='hm-liber-ii-figura_aa-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_21',
                rel_docsrc='harmonices_mundi/liber_ii/prop_21',
                heading='Propositio XXI — Quatuor vel Plurium Specierum Impossibilitas',
                canonical_id='II.Prop. XXI',
                order=10,
                anchor='hm-liber-ii-prop_21-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/axioma_22',
                rel_docsrc='harmonices_mundi/liber_ii/axioma_22',
                heading='Axioma XXII — De Tribus Angulis Planis',
                canonical_id='II.Ax. XXII',
                order=11,
                anchor='hm-liber-ii-axioma_22-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_23',
                rel_docsrc='harmonices_mundi/liber_ii/prop_23',
                heading='Propositio XXIII — Duo Anguli Imparilaterae Cum Tertio',
                canonical_id='II.Prop. XXIII',
                order=12,
                anchor='hm-liber-ii-prop_23-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_24',
                rel_docsrc='harmonices_mundi/liber_ii/prop_24',
                heading='Propositio XXIV — Tres Anguli Trium Specierum Cum Una Imparilatera',
                canonical_id='II.Prop. XXIV',
                order=13,
                anchor='hm-liber-ii-prop_24-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_25',
                rel_docsrc='harmonices_mundi/liber_ii/prop_25',
                heading='Propositio XXV: Quinque Corpora Regularia',
                canonical_id='Prop. XXV',
                order=14,
                anchor='hm-liber-ii-prop_25-la',
                extra_anchors=('hm-liber-ii-prop_25_28-la',),
                folio_order=('0073', '0074', '0083', '0084', '0081'),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_26',
                rel_docsrc='harmonices_mundi/liber_ii/prop_26',
                heading='Propositio XXVI: Duo Corpora Regularia Stellata',
                canonical_id='Prop. XXVI',
                order=15,
                anchor='hm-liber-ii-prop_26-la',
                folio_order=('0084', '0081'),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_27',
                rel_docsrc='harmonices_mundi/liber_ii/prop_27',
                heading='Propositio XXVII: Duo Corpora ex Rhombis',
                canonical_id='Prop. XXVII',
                order=16,
                anchor='hm-liber-ii-prop_27-la',
                folio_order=('0085', '0081'),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/prop_28',
                rel_docsrc='harmonices_mundi/liber_ii/prop_28',
                heading='Propositio XXVIII: Tredecim Corpora Archimedea',
                canonical_id='Prop. XXVIII',
                order=17,
                anchor='hm-liber-ii-prop_28-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/consectarium_29',
                rel_docsrc='harmonices_mundi/liber_ii/consectarium_29',
                heading='Consectarium XXIX — Duodecim Figurae Congruae & Sex Gradus Congruentiae',
                canonical_id='II.Cons. XXIX',
                order=18,
                anchor='hm-liber-ii-consectarium_29-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_ii/consectarium_30',
                rel_docsrc='harmonices_mundi/liber_ii/consectarium_30',
                heading='Consectarium XXX — Discrimen inter Demonstrationem & Congruentiam (Finis Libri II)',
                canonical_id='II.Cons. XXX',
                order=19,
                anchor='hm-liber-ii-consectarium_30-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/prooemium',
                rel_docsrc='harmonices_mundi/liber_iii/prooemium',
                heading='Prooemium — De Causis Harmonicarum Proportionum & Ptolemaei Harmonica',
                canonical_id='III.Prooemium',
                order=1,
                anchor='hm-liber-iii-prooemium-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_01',
                rel_docsrc='harmonices_mundi/liber_iii/cap_01',
                heading='Caput I — Ortus Consonantiarum ex Causis Suis Propriis',
                canonical_id='III.Cap. I',
                order=2,
                anchor='hm-liber-iii-cap_01-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_02',
                rel_docsrc='harmonices_mundi/liber_iii/cap_02',
                heading='Caput II — De Septem Chordae Sectionibus Harmonicis',
                canonical_id='III.Cap. II',
                order=3,
                anchor='hm-liber-iii-cap_02-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_03',
                rel_docsrc='harmonices_mundi/liber_iii/cap_03',
                heading='Caput III — De Medietatibus Harmonicis & Trinitate Concordantium Sonorum',
                canonical_id='III.Cap. III',
                order=4,
                anchor='hm-liber-iii-cap_03-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_04',
                rel_docsrc='harmonices_mundi/liber_iii/cap_04',
                heading='Caput IV — Ortus & Denominatio Intervallorum Usualium seu Concinnorum',
                canonical_id='III.Cap. IV',
                order=5,
                anchor='hm-liber-iii-cap_04-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_05',
                rel_docsrc='harmonices_mundi/liber_iii/cap_05',
                heading='Caput V — Sectio & Denominatio Consonantiarum per Sua Intervalla Usualia',
                canonical_id='III.Cap. V',
                order=6,
                anchor='hm-liber-iii-cap_05-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_06',
                rel_docsrc='harmonices_mundi/liber_iii/cap_06',
                heading='Caput VI — De Cantus Generibus, Duro & Molli',
                canonical_id='III.Cap. VI',
                order=7,
                anchor='hm-liber-iii-cap_06-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_07',
                rel_docsrc='harmonices_mundi/liber_iii/cap_07',
                heading='Caput VII — Proportio Omnium Octo Sonorum Usualium Unius Diapason',
                canonical_id='III.Cap. VII',
                order=8,
                anchor='hm-liber-iii-cap_07-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_08',
                rel_docsrc='harmonices_mundi/liber_iii/cap_08',
                heading='Caput VIII — De Numero & Ordine Minimorum Intervallorum Unius Diapason',
                canonical_id='III.Cap. VIII',
                order=9,
                anchor='hm-liber-iii-cap_08-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_09',
                rel_docsrc='harmonices_mundi/liber_iii/cap_09',
                heading='Caput IX — De Diagrammate, Lineis, Notis & Scala Musica',
                canonical_id='III.Cap. IX',
                order=10,
                anchor='hm-liber-iii-cap_09-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_10',
                rel_docsrc='harmonices_mundi/liber_iii/cap_10',
                heading='Caput X — De Tetrachordis & Usu Syllabarum Ut, Re, Mi, Fa, Sol, La',
                canonical_id='III.Cap. X',
                order=11,
                anchor='hm-liber-iii-cap_10-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_11',
                rel_docsrc='harmonices_mundi/liber_iii/cap_11',
                heading='Caput XI — De Compositione Systematum Majorum & Corollaria Arithmetica',
                canonical_id='III.Cap. XI',
                order=12,
                anchor='hm-liber-iii-cap_11-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_12',
                rel_docsrc='harmonices_mundi/liber_iii/cap_12',
                heading='Caput XII — De Consonantiis Adulterinis',
                canonical_id='III.Cap. XII',
                order=13,
                anchor='hm-liber-iii-cap_12-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_13',
                rel_docsrc='harmonices_mundi/liber_iii/cap_13',
                heading='Caput XIII — Quid sit Cantus Naturaliter Concinnus & Aptus',
                canonical_id='III.Cap. XIII',
                order=14,
                anchor='hm-liber-iii-cap_13-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_14',
                rel_docsrc='harmonices_mundi/liber_iii/cap_14',
                heading='Caput XIV — De Modis Melodiarum, Quas Tonos Vocant',
                canonical_id='III.Cap. XIV',
                order=15,
                anchor='hm-liber-iii-cap_14-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_15',
                rel_docsrc='harmonices_mundi/liber_iii/cap_15',
                heading='Caput XV — Qui Modi vel Toni, Quibus Serviant Affectibus',
                canonical_id='III.Cap. XV',
                order=16,
                anchor='hm-liber-iii-cap_15-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iii/cap_16',
                rel_docsrc='harmonices_mundi/liber_iii/cap_16',
                heading='Caput XVI — De Rationibus Politicis & Tribus Medietatibus',
                canonical_id='III.Cap. XVI',
                order=17,
                anchor='hm-liber-iii-cap_16-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/praeambulum',
                rel_docsrc='harmonices_mundi/liber_iv/praeambulum',
                heading='Praeambulum & Ratio Ordinis',
                canonical_id='IV.Praeambulum',
                order=1,
                anchor='hm-liber-iv-praeambulum-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_01',
                rel_docsrc='harmonices_mundi/liber_iv/cap_01',
                heading='Caput I — De Essentia Proportionum Harmonicarum tam Sensilium quam Intellectualium',
                canonical_id='IV.Cap. I',
                order=2,
                anchor='hm-liber-iv-cap_01-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_02',
                rel_docsrc='harmonices_mundi/liber_iv/cap_02',
                heading='Caput II — Quot Qualesque Sint Animae Facultates Secundum Harmonias',
                canonical_id='IV.Cap. II',
                order=3,
                anchor='hm-liber-iv-cap_02-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_03',
                rel_docsrc='harmonices_mundi/liber_iv/cap_03',
                heading='Caput III — Quae Sint Genera Τῶν Ἡρμοσμένων',
                canonical_id='IV.Cap. III',
                order=4,
                anchor='hm-liber-iv-cap_03-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_04',
                rel_docsrc='harmonices_mundi/liber_iv/cap_04',
                heading='Caput IV — Quid Discriminis sit inter Harmonias Quarto et Tertio Libro Consideratas',
                canonical_id='IV.Cap. IV',
                order=5,
                anchor='hm-liber-iv-cap_04-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_05',
                rel_docsrc='harmonices_mundi/liber_iv/cap_05',
                heading='Caput V — De Causis Efficacium Configurationum, Earumque Numero & Ordine Graduum',
                canonical_id='IV.Cap. V',
                order=6,
                anchor='hm-liber-iv-cap_05-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_06',
                rel_docsrc='harmonices_mundi/liber_iv/cap_06',
                heading='Caput VI — Quae sit Cognatio Aspectibus cum Consonantiis Musicis',
                canonical_id='IV.Cap. VI',
                order=7,
                anchor='hm-liber-iv-cap_06-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_iv/cap_07',
                rel_docsrc='harmonices_mundi/liber_iv/cap_07',
                heading='Caput VII — Epilogus, de Natura Sublunari, Facultatibusque Animae Inferioribus',
                canonical_id='IV.Cap. VII',
                order=8,
                anchor='hm-liber-iv-cap_07-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/prooemium',
                rel_docsrc='harmonices_mundi/liber_v/prooemium',
                heading='Prooemium Libri V — Jacio en Aleam & Capita Libri Quinti',
                canonical_id='V.Prooemium',
                order=0,
                anchor='hm-liber-v-prooemium-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_01',
                rel_docsrc='harmonices_mundi/liber_v/cap_01',
                heading='Caput I — De Quinque Figuris Solidis Regularibus',
                canonical_id='V.Cap. I',
                order=1,
                anchor='hm-liber-v-cap_01-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_02',
                rel_docsrc='harmonices_mundi/liber_v/cap_02',
                heading='Caput II — De Cognatione Proportionum Harmonicarum cum Quinque Figuris Regularibus',
                canonical_id='V.Cap. II',
                order=2,
                anchor='hm-liber-v-cap_02-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_03_prop_08',
                rel_docsrc='harmonices_mundi/liber_v/cap_03_prop_08',
                heading='Caput III — Summa Doctrinae Astronomicae (incl. Propositio VIII — Lex Tertia)',
                canonical_id='V.Cap. III Prop. VIII',
                order=3,
                anchor='hm-cap_03_prop_08-la',
                folio_order=('0274', '0275', '0276', '0279', '0280', '0281', '0282', '0283', '0284', '0278'),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_04',
                rel_docsrc='harmonices_mundi/liber_v/cap_04',
                heading='Caput IV — In Quibusnam Rebus Motuum Extremorum Consonent Harmoniae',
                canonical_id='V.Cap. IV',
                order=4,
                anchor='hm-cap_04-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_05',
                rel_docsrc='harmonices_mundi/liber_v/cap_05',
                heading='Caput V — Quod in Systemate Musico Claves & Tonorum Loca Motibus Expressa Sint',
                canonical_id='V.Cap. V',
                order=5,
                anchor='hm-cap_05-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_06',
                rel_docsrc='harmonices_mundi/liber_v/cap_06',
                heading='Caput VI — In Extremitatibus Motuum Planetariorum Expressos Esse Modos Seu Tonos Musicos',
                canonical_id='V.Cap. VI',
                order=6,
                anchor='hm-cap_04_09-la',
                extra_anchors=('hm-cap_06-la',),
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_07',
                rel_docsrc='harmonices_mundi/liber_v/cap_07',
                heading='Caput VII — De Harmoniis Universalibus Omnium Sex Planetarum',
                canonical_id='V.Cap. VII',
                order=7,
                anchor='hm-cap_07-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_08',
                rel_docsrc='harmonices_mundi/liber_v/cap_08',
                heading='Caput VIII — Quatuor Vocum Coelestium Officia in Cantu Sphaerarum',
                canonical_id='V.Cap. VIII',
                order=8,
                anchor='hm-cap_08-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_09',
                rel_docsrc='harmonices_mundi/liber_v/cap_09',
                heading='Caput IX — Ortus Eccentricitatum ex Procuratione Harmoniarum',
                canonical_id='V.Cap. IX',
                order=9,
                anchor='hm-cap_09-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/cap_10',
                rel_docsrc='harmonices_mundi/liber_v/cap_10',
                heading='Caput X — Epilogus de Sole, Coniecturalis (Finis Operis)',
                canonical_id='V.Cap. X',
                order=10,
                anchor='hm-liber-v-cap_10-la',
            ),
            UnitSpec(
                unit_id='harmonices_mundi/liber_v/appendix',
                rel_docsrc='harmonices_mundi/liber_v/appendix',
                heading='Appendix ad Librum V Harmonicorum & Emendanda in Opere',
                canonical_id='V.Appendix',
                order=11,
                anchor='hm-liber-v-appendix-la',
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

    # Assign each footnote definition block (`.. [#label] ...`) to the segment whose body cites it
    # (falling back to the last non-empty segment if uncited).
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
            while i < len(lines) and (
                lines[i].startswith(opt_indent) and lines[i].strip().startswith(":")
            ):
                opts.append(lines[i])
                i += 1
            has_class = any(o.strip().startswith(":class:") for o in opts)
            if not has_class:
                opts.append(f"{opt_indent}:class: archival-plate")
            elif not any("archival-plate" in o for o in opts if o.strip().startswith(":class:")):
                opts = [
                    f"{o} archival-plate" if o.strip().startswith(":class:") else o
                    for o in opts
                ]
            out.extend(opts)
            continue
        out.append(line)
        i += 1
    return "\n".join(out) + ("\n" if rst_text.endswith("\n") else "")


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
                title_gfx_report = sync_unit_graphics(
                    [title_rec],
                    docsrc_edition_dir,
                    invert_art_pngs=True,
                    prune_superseded_pngs=True,
                )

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
        track_path = unit_dir / unit_spec.track_filename
        en_path = unit_dir / "index.rst"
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
            if en_path.is_file():
                en_txt = en_path.read_text(encoding="utf-8")
                en_txt = strip_superseded_png_pictures(en_txt, folios)
                en_txt = _ensure_archival_plate_class(en_txt, inverted_art_files)
                en_txt = migrate_inline_folios_to_frontmatter(
                    en_txt,
                    edition_slug=spec.edition_slug,
                    explicit_folios=[f"{spec.edition_slug}:{f.folio_id}" for f in folios],
                )
                en_path.write_text(en_txt, encoding="utf-8")
            gfx_report = sync_unit_graphics(
                folios,
                unit_dir,
                invert_art_pngs=True,
                prune_superseded_pngs=True,
            )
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

    if write:
        title_la = docsrc_edition_dir / "title-la.rst"
        if title_la.is_file():
            t_txt = title_la.read_text(encoding="utf-8")
            if ".. folio::" in t_txt:
                t_migrated = migrate_inline_folios_to_frontmatter(
                    t_txt,
                    edition_slug=spec.edition_slug,
                )
                title_la.write_text(t_migrated, encoding="utf-8")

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
