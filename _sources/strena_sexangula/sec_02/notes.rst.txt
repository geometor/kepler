:type: notes
:layout: book
:canonical_id: § 2
:order: 2
:folio: strena_sexangula:0028

.. _strena-sec_02-notes:

Part II: Notes & Provenance
===========================

The Maraldi Angle of the Honeycomb Rhombus
------------------------------------------

In ``geometor.kepler.strena_packing.analyze_rhombic_dodecahedron``, each face of the Rhombic Dodecahedron has half-diagonals :math:`\sqrt{2}` and :math:`1` and edge length :math:`\sqrt{3}`. By the law of cosines on the rhombus triangles:

.. math::

   \cos\alpha_{\text{obtuse}} = \frac{3 + 3 - 8}{2 \cdot 3} = -\frac{1}{3} \implies \alpha_{\text{obtuse}} = \arccos\!\left(-\frac{1}{3}\right) \approx 109^\circ 28' 16'',

the celebrated **Maraldi tetrahedral angle** (rediscovered experimentally in beehives by Giacomo Filippo Maraldi in 1712), minimizing wax surface area for a given hexagonal cell volume!

.. picture:: /_static/figures/fig04_rhombic_dodecahedron_voronoi.svg
   :alt: Orthographic 3D Projection of Kepler's Space-Filling Rhombic Dodecahedron
   :caption: Modern GEOMETOR projection of Kepler's space-filling Rhombic Dodecahedron (``geometor.kepler.strena_packing``).

.. list-table:: Kepler's Two Isohedral Rhombic Polyhedra (``geometor.kepler.strena_packing``)
   :header-rows: 1
   :widths: 24 14 18 18 26

   * - Polyhedron
     - :math:`F / V / E`
     - Diagonal Ratio
     - Dihedral Angle
     - Dual / Space-Filling Property
   * - **Rhombic Dodecahedron** (*Dodecaedron Rhombicum*)
     - :math:`12 / 14 / 24`
     - :math:`\sqrt{2} : 1` (:math:`Q = 2`)
     - :math:`120^\circ` (:math:`\cos\theta = -\frac{1}{2}`)
     - Dual of Cuboctahedron; **3D Voronoi space-filler** (:math:`3 \times 120^\circ = 360^\circ`)
   * - **Rhombic Triacontahedron** (*Triacontaedron Rhombicum*)
     - :math:`30 / 32 / 60`
     - :math:`\phi : 1` (:math:`Q = \phi + 1`)
     - :math:`144^\circ` (:math:`\cos\theta = -\frac{\phi}{2}`)
     - Dual of Icosidodecahedron; golden icosahedral zonohedron

Transcription & Provenance
--------------------------

* **Latin Witness**: *Public-domain Neo-Latin text from Ioannis Kepleri S. Cæs. Maiest. Mathematici Strena seu de Nive Sexangula* (:cite:`Frankfurt am Main: Tampach, 1611 <kepler:1611:strena>`; :cite:`ed. Ch. Frisch, Vol. VII, pp. 718–722 <frisch:1868:v7>`).
* **English Track**: *Original GEOMETOR English translation from Johannes Kepler's Strena seu de Nive Sexangula, §§4–9* (:cite:`Frankfurt am Main: Tampach, 1611 <kepler:1611:strena>`; :cite:`Frisch VII, pp. 718–722 <frisch:1868:v7>`).
* **Folio Scan**: Verified 300-DPI scan ``strena_sexangula:0029`` (p. 7).

.. BEGIN FOLIO PROVENANCE

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0028``–``0030`` (pp. 6–8) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/kepler/tree/main/resources/strena_sexangula/folios>`_ · `Edit this unit <https://github.com/geometor/kepler/tree/main/docsrc/strena_sexangula/sec_02>`_.

.. END FOLIO PROVENANCE
