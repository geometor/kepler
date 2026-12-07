:type: notes
:layout: book
:canonical_id: I.Prop. XLVI
:order: 47
:folio: harmonices_mundi:0058

.. _hm-liber-i-prop_46-notes:

Proposition XLVI: Notes & Provenance
====================================

Exact Algebraic Structure of Kepler's Trisection Cubic
------------------------------------------------------

For a unit circle (:math:`R = 1`), the chord of a central angle :math:`\theta` is :math:`\operatorname{crd}(\theta) = 2\sin(\theta/2)`. From the triple-angle identity :math:`\sin(3\alpha) = 3\sin\alpha - 4\sin^3\alpha` (with :math:`\alpha = \theta/6`), multiplying by :math:`2` yields :person:`Bürgi's <buergi>` exact trisection equation (p. 41 [impr. 43], fol. ``0059``):

.. math::

   c = 2\sin\!\left(\frac{\theta}{2}\right) = 3x - x^3, \qquad x = 2\sin\!\left(\frac{\theta}{6}\right) = \operatorname{crd}\!\left(\frac{\theta}{3}\right).

For Kepler's worked example :math:`\theta = 48^\circ` (:math:`c = 2\sin 24^\circ \approx 0.813473`):

* Kepler's convergent fixed-point scheme :math:`x_0 = c/3`, :math:`x_{k+1} = (c + x_k^3)/3` climbs monotonically to the smallest positive root :math:`x = \operatorname{crd}(16^\circ) = 2\sin 8^\circ \approx 0.278346`.
* The other two real roots of :math:`3x - x^3 = c` correspond to :math:`\operatorname{crd}(104^\circ) = \operatorname{crd}(256^\circ) = 2\sin 52^\circ \approx 1.576022` (trisecting :math:`360^\circ - 48^\circ = 312^\circ`) and :math:`-\operatorname{crd}(136^\circ) = -\operatorname{crd}(224^\circ) = -2\sin 68^\circ \approx -1.854368` (trisecting :math:`360^\circ + 48^\circ = 408^\circ` and :math:`360^\circ + 312^\circ = 672^\circ`), matching Kepler's complete enumeration on p. 42 (fol. ``0060``).

Classical Sources & Early-Modern Context
----------------------------------------

* **:person:`Pappus of Alexandria <pappus>`**: Kepler draws directly on Commandino's Latin translation of *Synagoge* Book IV (1588), citing Pappus's classification of problems into *Plana*, *Solida*, and *Linearia*, the hyperbola trisection (IV.31), and the quadratrix/spiral multisection (IV.35).
* **Christoph Clavius**: The 1619 edition misprints ``lib. XIII. proposit. 25`` on p. 42 (fol. ``0060``) for Book VIII, Prop. 25 of Clavius's *Geometria Practica* (1604), where Nicomedes's conchoid is used for angle multisection.
* **François Viète & the Belgian Geometers**: Kepler refers to Viète's *Supplementum Geometriae* (1593), which explicitly adopted a *neusis* (verging-ruler) postulate to solve cubics, trisect angles, and construct the regular heptagon—together with Netherlandish contemporaries such as Adriaan van Roomen (*Adrianus Romanus*) and Ludolph van Ceulen.
* **Two Mean Proportionals & Wantzel (1837)**: Kepler's closing bridge metaphor (*pons jacet in adversa ripa*, p. 44) links general angle trisection directly to the Delian problem of two mean proportionals (cube duplication), both later proven impossible by straightedge and compass in :person:`Wantzel <wantzel>` (:cite:`1837 <wantzel:1837>`).

Transcription & Provenance
--------------------------

* **Latin Witness**: *Public-domain Neo-Latin text from Ioannis Keppleri Harmonices Mundi Liber I, Propositio XLVI* (:cite:`Linz, 1619, pp. 40–44 <kepler:1619:hm>`; :cite:`ed. Ch. Frisch, Vol. V <frisch:1864:v5>`). Note that page 41 (fol. ``0059``) is misprinted ``43`` in the 1619 editio princeps.
* **English Track**: *Original GEOMETOR English translation from Johannes Kepler's Harmonices Mundi Liber I, Propositio XLVI* (:cite:`Linz, 1619, pp. 40–44 <kepler:1619:hm>`).
* **Folio Scans**: Verified 300-DPI scans ``harmonices_mundi:0058``–``0062`` (pp. 40–44).

.. BEGIN FOLIO PROVENANCE

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0058``–``0062`` (pp. 40–44) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/kepler/tree/main/resources/harmonices_mundi/folios>`_ · `Edit this unit <https://github.com/geometor/kepler/tree/main/docsrc/harmonices_mundi/liber_i/prop_46>`_.

.. END FOLIO PROVENANCE
