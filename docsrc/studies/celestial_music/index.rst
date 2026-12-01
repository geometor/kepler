:title: Celestial Music & 5-Limit Just-Intonation Studio
:order: 2
:breadcrumb_title: Celestial Music Studio
:excerpt: Exact SymPy Rational 5-limit Just-Intonation realization of Kepler's seven planetary melodies (folio 0299), Four Universal Creation Chords (folios 0301–0302), and the 1596/1619 vibrating brass monochord.
:card_image: harmonices_mundi/liber_v/cap_06/0299.g1.png
:media_style: dark-plate

.. _harmonices-audio-studio:
.. _study-celestial-music:

Celestial Music & 5-Limit Just-Intonation Studio
================================================

.. rubric:: Live Acoustic Reconstruction of *Harmonices Mundi* Book V (Linz, 1619, Folios ``0297``–``0302``) & *Mysterium* Caput XII (1596, Folio ``0050``)

Hear :person:`Johannes Kepler's <kepler>` *Music of the Spheres* synthesized in **100% exact 5-limit Just Intonation** (computed over ``sympy.Rational`` frequencies in ``geometor.kepler.music`` directly from the 1619 Linz score engravings). Ignite the **Live Keplerian Orbital Orrery** (each planet singing its instantaneous angular velocity :math:`\omega \propto 1/r^2` as consonance beams flash across pure intervals), play all **Seven 1619 Planetary Melodies** (including Earth's *MI–FA–MI* and Mercury's 14-note arpeggio), strike all **Four Universal Six-Planet Creation Chords** (pp. 209–210), or pluck the **Vibrating Brass Monochord** comparing constructible (*scibilia*) versus non-constructible (7, 9) string divisions.

Interactive Web Audio Synthesizer
---------------------------------

.. raw:: html

   <div class="kepler-cad-studio" data-scene="harmonices_audio_studio">
     <iframe class="kepler-audio-iframe" src="../../_static/harmonices-mundi-studio.html?embed=1&amp;tab=orrery" title="Interactive Celestial Music Studio — Kepler Harmonices Mundi (1619)" loading="lazy"></iframe>
     <div class="kepler-cad-caption">
       <span><strong>Harmonices Mundi (1619, Folios 0297–0302)</strong> · Live Web Audio Synthesizer (Exact 5-Limit Just Intonation · 12-TET Comparison · Cathedral Reverb)</span>
       <span>
         <a href="../../_static/harmonices-mundi-studio.html" target="_blank" rel="noopener">Full-Screen Music Studio ↗</a> ·
         <a href="../../_static/audio/kepler_planetary_motet.mp3" download>Planetary Motet .MP3</a> ·
         <a href="../../_static/audio/kepler_creation_chords.mp3" download>Creation Chords .MP3</a> ·
         <a href="../../_static/audio/kepler_harmonices_1619.mid" download>Microtonal .MIDI</a>
       </span>
     </div>
   </div>

Rendered Cathedral Organ Realizations
-------------------------------------

.. raw:: html

   <div class="kepler-audio-bar">
     <div class="kepler-audio-card">
       <div class="kepler-audio-card-title">Seven-Voice Planetary Motet (Folio 0299, p. 207)</div>
       <div class="kepler-audio-card-meta">Exact Just-Intonation stereo cathedral organ realization of Saturn, Jupiter, Mars, Earth (<em>MI–FA–MI</em>), Venus, Mercury's 14-note arpeggio, and the Moon.</div>
       <audio controls preload="metadata" src="../../_static/audio/kepler_planetary_motet.mp3"></audio>
     </div>
     <div class="kepler-audio-card">
       <div class="kepler-audio-card-title">Four Universal Creation Chords (Folios 0301–0302, pp. 209–210)</div>
       <div class="kepler-audio-card-meta">Kepler's four rare six-planet harmonic alignments—<em>Genus Durum</em> (G Major &amp; C Major) and <em>Genus Molle</em> (G Minor &amp; E♭/C Minor)—realized in pure harmonic ratios.</div>
       <audio controls preload="metadata" src="../../_static/audio/kepler_creation_chords.mp3"></audio>
     </div>
   </div>

Primary Book References
-----------------------

* :ref:`Mysterium Cosmographicum, Chapter XII <mc-cap_12-en>` — 1596 musical monochord ratios (folio ``0050``) and inscribed harmonic polygons (folio ``0052``).
* :ref:`Harmonices Mundi, Book V, Chapter VI <hm-cap_06-en>` — Archival 1619 score engraving of the seven planetary melodies (folio ``0299``).
* :ref:`Harmonices Mundi, Book V, Chapter VII <hm-cap_07-en>` — Four Universal Six-Planet Creation Chords (folios ``0301``–``0302``).
* :ref:`Cross-Corpus Geometric Concordance <kepler-concordance>` — Exact symbolic verifiers in ``geometor.kepler.music`` and ``geometor.kepler.harmonices_geometry``.
