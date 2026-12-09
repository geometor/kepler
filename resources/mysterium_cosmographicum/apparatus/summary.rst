:type: summary
:layout: book
:canonical_id: Mysterium Cosmographicum

.. _mysterium-cosmographicum-summary:

The Cosmographic Mystery: Summary
=================================

Overview & Guiding Principle
----------------------------

Published in Tübingen in 1596 (with Kepler's *Notae Authoris* added in 1621), *Mysterium Cosmographicum* is :person:`Johannes Kepler's <kepler>` first major treatise and the boldest *a priori* geometric defense of :person:`Nicolaus Copernicus's <copernicus>` heliocentric cosmology. Kepler asks three foundational questions about the architecture of the solar system: **why are there exactly six planets**, **why are their orbits spaced at their observed ratios**, and **why do outer planets move more slowly than inner ones?**

Core Argument Across the Treatise
---------------------------------

1. **Physical Realism & Copernican Defense (*Praefatio* & Cap. I)**: Kepler rejects *ex falso quodlibet* instrumentalism, demonstrates through **Tabella I–II** how Earth's four Copernican motions eliminate eleven Ptolemaic circles, and recounts his July 19, 1595 Graz discovery of nested polygonal and polyhedral ratios.
2. **The Five Platonic Solids Between Six Orbs (Cap. II–XI)**: Drawing directly from :ref:`Euclid's Elements XIII.13 <euclid:xiii.13>`–:ref:`18 <euclid:xiii.18>` and :person:`Nicholas of Cusa's <cusanus>` distinction between the **Curved** and the **Straight**, Kepler nests the five regular solids in strict order between the six Copernican spheres (**Tabula III**):
   - Saturn $\supset$ **Cube** $\supset$ Jupiter $\supset$ **Tetrahedron** $\supset$ Mars $\supset$ **Dodecahedron** $\supset$ Earth $\supset$ **Icosahedron** $\supset$ Venus $\supset$ **Octahedron** $\supset$ Mercury.
3. **The Two Great Treasures & Exact Polyhedral Ratios (Cap. XII–XV)**: Kepler identifies the Pythagorean theorem (:just:`I.47 <euclid:i.47>`) and the division in extreme and mean ratio (:just:`II.11 <euclid:ii.11>`, :just:`VI.30 <euclid:vi.30>`) as geometry's "two great treasures," derives exact insphere/circumsphere ratios proving polar duality ($\text{Cube} \leftrightarrow \text{Octahedron}$ with $Q = 1/3$; $\text{Dodecahedron} \leftrightarrow \text{Icosahedron}$ with $Q = \frac{5 + 2\sqrt{5}}{15}$), and tests them empirically against Copernican distances (**Tabella IV**).
4. **Solar Motive Soul & Empirical Reckoning (Cap. XVI–XXIII)**: Confronting residual discrepancies between pure polyhedral spacing and Copernicus's eccentricities, Kepler introduces a physical central force (*anima motrix*) radiating from the Sun—planting the seed for his elliptical laws and later *Harmonices Mundi*.

Cross-Corpus Connections & Studies
----------------------------------

* **Interactive 3D Reconstruction**: Explore the parametric 13-group 3D CAD studio of **Tabula III** in :ref:`Tabula III — 3D Parametric CAD Reconstruction <study-tabula-iii>` and compare the Caput XII monochord ratios in the :ref:`Celestial Music Studio <study-celestial-music>`.
* **Exact Symbolic Verification**: Every nested sphere ratio, polar duality proof, and the 1595 Graz Great-Conjunction construction are verified over exact SymPy radical fields in ``geometor.kepler.mysterium_spheres``.
* **Concordance**: See the :ref:`Cross-Corpus Geometric Concordance <kepler-concordance>` linking *Mysterium* to ``euclid``/``elements`` (:ref:`IV.2 <euclid:iv.2>`–:ref:`5 <euclid:iv.5>`, :ref:`XIII.13 <euclid:xiii.13>`–:ref:`18 <euclid:xiii.18>`), ``divine``, ``pacioli``, ``proclus``, and ``wildberger``.
