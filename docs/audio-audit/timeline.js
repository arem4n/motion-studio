/* Pieza de auditoría de sonido: las 9 señales, una por una, aisladas.
 * La señal N tiene su pico en PEAK0 + N*SPACING (el kit coloca cada cue para que su PICO caiga en t; whoosh y riser terminan en t).
 * scripts/audit_sfx.py lee estos mismos tiempos: si cambias PEAK0/SPACING/CUES aquí, cámbialos allí. */
var CUES = ['hit', 'thud', 'tick', 'step', 'pop', 'shimmer', 'whoosh', 'riser', 'sub'];
var PEAK0 = 1.2, SPACING = 2.5, RISER_DUR = 0.9;
window.SCENE = {
  bg: '#0c0c0f',
  build: function (MG, T, S, tl) {
    var sc = S.scene('main'); MG.show(tl, sc, 0);
    MG.text(sc, { text: 'AUDITORÍA DE SONIDO', x: S.w / 2, y: S.h * 0.14, w: S.w * 0.8, size: 44, weight: 700, align: 'center', valign: 'middle', font: 'var(--font-display)', color: '#8a8f99' });
    CUES.forEach(function (name, i) {
      var t = PEAK0 + i * SPACING;
      var lbl = MG.text(sc, { text: name.toUpperCase(), x: S.w / 2, y: S.h / 2, w: S.w * 0.8, size: 220, weight: 700, align: 'center', valign: 'middle', font: 'var(--font-display)', color: '#f4f1ea' });
      var sub = MG.text(sc, { text: (i + 1) + ' / ' + CUES.length, x: S.w / 2, y: S.h * 0.72, w: S.w * 0.8, size: 56, weight: 500, align: 'center', valign: 'middle', font: 'var(--font-display)', color: '#e8553d' });
      lbl = lbl.el; sub = sub.el;
      tl.set([lbl, sub], { autoAlpha: 0 }, 0);
      MG.in(tl, lbl, { how: 'fade', at: Math.max(0.05, t - 0.9), dur: 0.15 });
      MG.in(tl, sub, { how: 'fade', at: Math.max(0.05, t - 0.9), dur: 0.15 });
      MG.out(tl, lbl, { how: 'fade', at: t + 0.9, dur: 0.15 });
      MG.out(tl, sub, { how: 'fade', at: t + 0.9, dur: 0.15 });
      MG.cue(name, t, name === 'riser' ? { dur: RISER_DUR } : undefined);
    });
    return PEAK0 + (CUES.length - 1) * SPACING + 1.6 + 0.6;
  }
};
