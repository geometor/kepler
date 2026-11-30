:type: notes
:layout: book
:canonical_id: I.Prop. XLV
:order: 46
:folio: harmonices_mundi:0050

.. _hm-liber-i-prop_45-notes:

Proposition XLV: Notes & Provenance
===================================

Derivation of Bürgi's Chord Equation
------------------------------------

Let :math:`\zeta = e^{2\pi i / 7}` satisfy the cyclotomic equation :math:`1 + \zeta + \zeta^2 + \zeta^3 + \zeta^4 + \zeta^5 + \zeta^6 = 0`. Dividing through by :math:`\zeta^3` and setting :math:`x = \zeta + \zeta^{-1} = 2\cos(2\pi/7)` yields the irreducible cubic:

.. math::

   (x^3 - 3x) + (x^2 - 2) + x + 1 = 0 \implies x^3 + x^2 - 2x - 1 = 0.

In a unit circle (:math:`R = 1`), the regular heptagon side is :math:`y = 2\sin(\pi/7)`, so :math:`y^2 = 4\sin^2(\pi/7) = 2 - 2\cos(2\pi/7) = 2 - x`. Substituting :math:`x = 2 - u` (with :math:`u = y^2`) gives:

.. math::

   (2 - u)^3 + (2 - u)^2 - 2(2 - u) - 1 = -u^3 + 7u^2 - 14u + 7 = 0 \implies y^6 - 7y^4 + 14y^2 - 7 = 0,

recovering :person:`Jost Bürgi's <buergi>` exact Cossic sextic ``7 − 14ij + 7iiij − 1vj = 0`` (p. 36, fol. ``0054``), verified symbolically in ``geometor.kepler.harmonices_geometry.verify_heptagon_cubic_obstruction``. Its three positive roots :math:`2\sin(\pi/7), 2\sin(2\pi/7), 2\sin(3\pi/7)` are algebraically indistinguishable Galois conjugates over :math:`\mathbb{Q}`, matching Kepler's geometric observation that the single equation simultaneously represents the heptagon side :math:`BC` and both star diagonals :math:`BD` and :math:`BE`.

Modern Algebraic & Historical Commentary
----------------------------------------

* **Prime Polygons Beyond Five**: Kepler classifies all prime-sided regular polygons beyond the pentagon (:math:`7, 11, 13, 17, 19, \dots`) as non-constructible by straightedge and compass. Nearly two centuries later, :person:`Carl Friedrich Gauss <gauss>` (:cite:`1801 <gauss:1801>`, §§365–366) proved that a prime-sided :math:`p`-gon is constructible if and only if :math:`p` is a Fermat prime (:math:`3, 5, 17, 257, 65537`), while :person:`Pierre Laurent Wantzel <wantzel>` (:cite:`1837 <wantzel:1837>`) rigorously proved that irreducible cubics—and hence :math:`n = 7, 9, 11, 13, 19`—cannot be solved in quadratic radical towers, vindicating Kepler's degree-obstruction argument for the heptagon and hendecagon.
* **Quantitative Audit of the Renaissance Approximations (p. 39, fol. ``0057``)**:
  - **:person:`Albrecht Dürer's <duerer>` Heptagon** (:cite:`1525 <duerer:1525>`): :math:`\frac{1}{2}s_3 = \frac{\sqrt{3}}{2} R \approx 0.866025\,R` vs. exact :math:`s_7 = 2\sin(\pi/7) R \approx 0.867767\,R` (short by :math:`0.20\%`, confirming Kepler's *nimium breve*).
  - **Marquis of Malaspina's 1614 Chord**: :math:`\frac{5}{4} R = 1.25\,R` vs. exact :math:`\operatorname{crd}\!\left(\frac{3}{14}\cdot 360^\circ\right) = 2\sin(3\pi/14) R \approx 1.246980\,R` (excess by :math:`0.24\%`).
  - **Circulating Hendecagon (:math:`GH`)**: Exact symbolic evaluation of Kepler's diagram in :math:`\mathbb{Q}(\sqrt{3})` yields :math:`GH = \frac{\sqrt{264 + 129\sqrt{3}}}{39} R \approx 0.566101\,R` vs. exact :math:`s_{11} = 2\sin(\pi/11) R \approx 0.563465\,R` (excess by :math:`0.47\%`, confirming Kepler's *nimis longa* and his structural refutation that :math:`GH` belongs to the quadratic species of triangle and square rather than prime :math:`11`).
* **The *Non Entis* Theological Marginal Note (pp. 38–39)**: Kepler's friend who urged omitting the passage on God's omniscience was likely Michael Mästlin or Matthias Hafenreffer; Kepler preserved both the text and his bold defense that mathematical impossibilities are contradictions outside even divine action, since eternal geometry is identical with the divine essence.

Transcription & Provenance
--------------------------

* **Latin Witness**: *Public-domain Neo-Latin text from Ioannis Keppleri Harmonices Mundi Liber I, Propositio XLV* (:cite:`Linz, 1619, pp. 32–40 <kepler:1619:hm>`; :cite:`ed. Ch. Frisch, Vol. V <frisch:1864:v5>`).
* **English Track**: *Complete GEOMETOR English translation from Johannes Kepler's Harmonices Mundi Liber I, Propositio XLV* (:cite:`Linz, 1619, pp. 32–40 <kepler:1619:hm>`), restoring the full second half (pp. 36–40: epistemological critique of Bürgi's Coss, pentagon analysis, *Non Entis* scholium, Dürer, Malaspina, and hendecagon).
* **Folio Scans**: Verified 300-DPI scans ``harmonices_mundi:0050``–``0058`` (pp. 32–40). Unextracted 1619 woodcuts on ``0055`` (golden semicircle) and ``0057`` (Dürer heptagon and circulating hendecagon) are documented in their respective ``.notes.rst`` logs.

.. BEGIN FOLIO PROVENANCE

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Every paragraph and figure in this section is compiled directly from visually vetted per-folio transcriptions. Scholars can inspect the original 300-DPI scan, diplomatic transcription, and philological decision log for each folio below, or propose refinements directly via a GitHub Pull Request:

.. list-table:: Primary-Source Folio Traceability
   :header-rows: 1
   :widths: 14 14 14 58

   * - Folio
     - Printed Page
     - Signature
     - Source Witness & Decision Log (GitHub)
   * - ``0050``
     - 32
     - D4v
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0050.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0050.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0050.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0050.json>`_
   * - ``0051``
     - 33
     - E1r
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0051.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0051.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0051.notes.rst>`_
   * - ``0052``
     - 34
     - E1v
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0052.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0052.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0052.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0052.json>`_
   * - ``0053``
     - 35
     - E2r
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0053.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0053.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0053.notes.rst>`_
   * - ``0054``
     - 36
     - E2v
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0054.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0054.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0054.notes.rst>`_
   * - ``0055``
     - 37
     - E3r
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0055.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0055.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0055.notes.rst>`_
   * - ``0056``
     - 38
     - E3v
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0056.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0056.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0056.notes.rst>`_
   * - ``0057``
     - 39
     - E4r
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0057.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0057.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0057.notes.rst>`_
   * - ``0058``
     - 40
     - E4v
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0058.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0058.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0058.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `harmonices_mundi/liber_i/prop_45 <https://github.com/geometor/kepler/blob/main/docsrc/harmonices_mundi/liber_i/prop_45>`_.

.. END FOLIO PROVENANCE
