:type: notes
:layout: book
:canonical_id: I.Prop. XLVII
:order: 48
:folio: harmonices_mundi:0062

.. _hm-liber-i-prop_47-notes:

Proposition XLVII: Notes & Provenance
=====================================

Exact Audit of Giordano Bruno's Nonagon Construction (p. 45)
------------------------------------------------------------

In *De Triplici Minimo et Mensura* (Frankfurt, 1591), Giordano Bruno of Nola proposed constructing the regular nonagon by circumscribing a rectangle :math:`GHKI` around an inscribed regular hexagon :math:`ABCDEF` (extending opposite sides :math:`BC` and :math:`EF` to meet tangents at :math:`A` and :math:`D`) and drawing diagonal :math:`IH` through center :math:`L` to cut the circle at :math:`M` and :math:`N`.

Letting diameter :math:`d = 1` (:math:`R = AL = \frac{1}{2}`, so :math:`AL^2 = \frac{4}{16}`), Kepler verifies every step in exact rational quadrance:

1. Since :math:`\angle ABH = 60^\circ` and :math:`\angle AHB = 90^\circ`, :math:`BH = \frac{1}{2}AB = \frac{1}{2}AL`, so :math:`BH^2 = \frac{1}{4}AL^2 = \frac{1}{16}` and :math:`AH^2 = \frac{3}{4}AL^2 = \frac{3}{16}`.
2. By Pythagoras, :math:`LH^2 = LA^2 + AH^2 = \frac{4}{16} + \frac{3}{16} = \frac{7}{16}`.
3. Dropping :math:`AO \perp LH`, similar right triangles :math:`\triangle AOH \sim \triangle LAH` yield:

.. math::

   AO^2 = \frac{AH^2 \cdot LA^2}{LH^2} = \frac{\frac{3}{16} \cdot \frac{4}{16}}{\frac{7}{16}} = \frac{12}{7 \cdot 16} = \frac{3}{28}\,d^2.

Hence :math:`\sin(\operatorname{arc} AN) = \frac{AO}{R} = \sqrt{\frac{3/28}{1/4}} = \sqrt{\frac{3}{7}} \approx 0.654654`, giving :math:`\operatorname{arc} AN = \arcsin(\sqrt{3/7}) \approx 40.8934^\circ` instead of :math:`40^\circ` (:math:`\sin 40^\circ \approx 0.642788`, error :math:`+0.893^\circ`). More deeply, :math:`2\cos(40^\circ)` satisfies the irreducible cubic :math:`x^3 - 3x + 1 = 0`, so :math:`\sin 40^\circ` cannot be *effabilis potentia* (square root of a rational number), confirming Kepler's structural refutation without even consulting a sine table.

Note on Modern Constructibility Theory
--------------------------------------

By the Gauss–Wantzel theorem (:cite:`Gauss 1801 <gauss:1801>`; :cite:`Wantzel 1837 <wantzel:1837>`), an odd regular :math:`n`-gon is constructible by straightedge and compass if and only if :math:`n` is a product of distinct Fermat primes. Kepler's Proposition XLVII is 100% exact for all odd prime squares (:math:`9, 25, 49, \dots`, none of which are constructible) and all non-Fermat primes and their multiples (:math:`7, 11, 13, 21, \dots`); only composite products involving the unexpected Fermat primes :math:`17, 257, 65537` (such as :math:`51 = 3 \times 17` or :math:`85 = 5 \times 17`) escaped his 1619 horizon.

Transcription & Provenance
--------------------------

* **Latin Witness**: *Public-domain Neo-Latin text from Ioannis Keppleri Harmonices Mundi Liber I, Propositio XLVII* (:cite:`Linz, 1619, pp. 44–45 <kepler:1619:hm>`; :cite:`ed. Ch. Frisch, Vol. V <frisch:1864:v5>`).
* **English Track**: *Original GEOMETOR English translation from Johannes Kepler's Harmonices Mundi Liber I, Propositio XLVII* (:cite:`Linz, 1619, pp. 44–45 <kepler:1619:hm>`).
* **Folio Scans**: Verified 300-DPI scans ``harmonices_mundi:0062``–``0063`` (pp. 44–45). The unextracted 1619 woodcut of Giordano Bruno's nonagon on ``0063`` is documented in ``0063.notes.rst``.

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
   * - ``0062``
     - 44
     - F2v
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0062.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0062.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0062.notes.rst>`_
   * - ``0063``
     - 45
     - F3r
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/kepler/main/resources/harmonices_mundi/folios/0063.png>`_ · `Transcription (.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0063.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/kepler/blob/main/resources/harmonices_mundi/folios/0063.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `harmonices_mundi/liber_i/prop_47 <https://github.com/geometor/kepler/blob/main/docsrc/harmonices_mundi/liber_i/prop_47>`_.

.. END FOLIO PROVENANCE
