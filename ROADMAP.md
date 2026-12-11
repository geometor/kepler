# GEOMETOR · Kepler Library Roadmap

Expanding `geometor/kepler` into a unified **Digital Scriptorium Book Codex Library** paired with 100% exact symbolic `SymPy` + `geometor.model` constructive geometry, calibrated `.euclid-graphic` SVGs, 3D parametric CAD, and QHD Studio media.

---

## Live Foundation (Currently Published)

1. ***Mysterium Cosmographicum*** (1596 / 1621) — Nested Platonic polyhedra, `Tabula III` 3D IngeTrazo/Blender orrery (`tabula_iii_3d/`), `mysterium_spheres.py`.
2. ***Epistola ad Mästlinum*** (1597) — Right triangle $(1, \sqrt{\phi}, \phi)$ (`harmonices_geometry.py`).
3. ***Strena seu de Nive Sexangula*** (1611) — Close sphere packing, Rhombic Dodecahedron & Triacontahedron, Fibonacci convergence (`strena_packing.py`).
4. ***Harmonices Mundi Libri I, II & V*** (1619) — Polygon *scibilitas*, 11 Archimedean tilings, Kepler's Third Law, 5-limit Just Intonation Web Audio engine (`harmonices_geometry.py`, `music.py`).

---

## Expansion Phases

### Phase A — Compact 100%-Geometric Fast Wins

1. ***Dioptrice* (Augsburg, 1611)** — `resources/dioptrice/` (`dioptrice_1611.pdf`)
   - **Scope:** ~116 folios, 141 numbered Euclidean Definitions, Axioms, Problems, and Propositions; ~38 crisp ray-tracing diagrams.
   - **Primary PD Witnesses:** BSB `bsb10905092`, IA `dioptricesevdemo00kepl`, Frisch *Opera Omnia* Vol. II (1859).
   - **Symbolic Engine:** `src/geometor/kepler/dioptrice.py` — exact rational ray-tracing (`θ_r = (2/3)θ_i`), thin-lens focus geometry ($f = R$, $f = 2R$), Galilean vs. Keplerian telescope `@proposition` verifiers.

2. ***Nova Stereometria Doliorum Vinariorum* (Linz, 1615)** — `resources/stereometria/` (`stereometria_1615.pdf`)
   - **Scope:** ~120 folios, ~45 diagrams, Part I (*Archimedean Supplement*: 92 solids of revolution — torus, *citrium* lemon, *malum* apple, conic spindles) + Part II (*Austrian Barrel*: optimal $h : d = 1 : \sqrt{2}$).
   - **Scholarly First:** No complete public-domain English translation exists; our 4-track bilingual edition provides a landmark original translation.
   - **Primary PD Witnesses:** ETH e-rara `10.3931/e-rara-11051`, BSB `bsb10144354`, IA `den-kbd-pil-21009000066F-001`, Frisch Vol. IV (1863).
   - **Symbolic Engine:** `src/geometor/kepler/stereometria.py` — exact $\pi$-symbolic solid volumes & zero-derivative extremum verifiers.

---

### Phase B — Flagship Codex: *Astronomia Nova* (1609)

`resources/astronomia_nova/` (`astronomia_nova_1609.pdf`, ~378 folios → ~78 Book Codex units across Parts I–V / Chapters 1–70, ~95–115 unique diagram families).

- **Primary PD Witnesses:** ETH e-rara `162514` (PDM 1.0), BSB `bsb11196682` (IIIF v3), IA Dibner `Astronomianovaa00Kepl`, Frisch Vol. III (1860).
- **Semantic Typography:** Kepler sets geometric proofs in *italic* (`.. enunciation::` / `.. assertion::`) and physical exposition in *roman*.
- **Staged Milestones:**
  - **Milestone B1:** Frontmatter, *Introductio*, *Tabula Synoptica* foldout + **Part I (Ch. 1–6)** + `an_equivalence.py` (Ptolemaic/Copernican/Tychonic frame equivalence).
  - **Milestone B2:** **Part II (Ch. 7–21)** + `an_vicarious.py` (Vicarious Hypothesis & 8-arcminute crisis).
  - **Milestone B3:** **Part III (Ch. 22–40)** + `an_triangulation.py` (Mars-beacon Earth triangulation & bisected eccentricity).
  - **Milestone B4:** **Part IV (Ch. 41–60)** + `an_ellipse_libration.py` + `an_area_law.py` (Ovoid → *via buccosa* / lunula → Exact Apollonian Ellipse + Area Law + Kepler's Equation $M = E - e \sin E$).
  - **Milestone B5:** **Part V (Ch. 61–70)** + `an_latitudes.py` (constant inclination orbital planes passing through the true Sun).

---

### Phase C — Projective Conics & Full Corpus Closure

1. ***Ad Vitellionem Paralipomena* (1604)** — Start with **Cap. IV §4 (*De Coni Sectionibus*)** (`bsb00007828`, `paralipomena_conics.py`: Principle of Continuity of Conics & coining of *focus*), then expand across all 11 chapters.
2. ***Mysterium Cosmographicum* 2nd Ed. *Notae Authoris* (1621)** — `bsb00142911` (25-year retrospective mathematical notes reconciled against Laws I–III).
3. ***Somnium* (1634)** & ***Chilias Logarithmorum* (1624 *Praecepta*)** — `somnium_lunar.py` (223 lunar-astronomy notes) and `chilias_logs.py` (Euclid Book V log proofs).
4. ***Epitome Astronomiae Copernicanae* (1618–1621)** — Books IV–V priority (`epitome_system.py`: unified 3-law synthesis), then Books I–III & VI–VII.
5. **Tier 3 Archival Gems** — *De Fundamentis Astrologiae* (1602), *De Stella Nova* (1606, `stella_nova.py`), and *Tabulae Rudolphinae* (1627 *Temple of Urania* plate + selected *Praecepta*).

---

## Copyright Hygiene Policy

All transcriptions use exclusively **17th-century *editiones principes*** and **Christian Frisch *Opera Omnia* (1858–1871)**. All modern copyrighted editions/translations (Donahue, Caspar, Peyroux, Rosen, Lear/Kirkwood, Wallis) remain strictly excluded per `resources/sources_manifest.json`.
