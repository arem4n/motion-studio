/*
 * FIXTURE de prueba de los efectos del kit (glow, chroma, glitch, scramble, ramp, particles, whip-pan). NO es una plantilla de estilo:
 * lo usa smoke_test.py (sección 2c) y sirve de ejemplo de uso. `?nofx=1` (render.py --query nofx=1) construye la MISMA escena sin los
 * efectos (las transiciones pasan a 'cut'): la prueba compara cada instante con y sin efecto para demostrar que el efecto dibuja algo.
 * Tiempos (s): scramble 0.3–1.2 · glow 1.2 · chroma 1.8–2.3 · particles 2.4–3.8 · glitch 4.0–4.5 · ramp 4.6–… · whip-pan 7.6–8.1 · fin quieto.
 */
window.SCENE = {
  bg: '#0c0c0f',
  build: function (MG, T, S, tl) {
    var NOFX = /[?&]nofx=1/.test(location.search), u = Math.min(S.w, S.h) / 1080, cx = S.w / 2;
    var FX = {
      scramble: 0.3, glow: 1.2, chroma: 1.8, particles: 2.4, glitch: 4.0, rampAt: 4.6, whip: 7.6
    };
    var C = { fg: '#f4f1ea', accent: '#ff4d2e', gold: '#ffd166' };

    /* ── escena 1: scramble → glow → chroma → partículas ── */
    var s1 = S.scene('uno'); MG.show(tl, s1, 0);
    var title = MG.text(s1, { text: 'SEÑAL', x: cx, y: S.h * 0.30, w: S.w * 0.88, size: 220 * u, weight: 800, align: 'center', font: 'var(--font-display)', color: C.fg });
    var dot = MG.box(s1, { x: cx - 90 * u, y: S.h * 0.55, w: 180 * u, h: 180 * u, bg: C.accent, radius: 90 * u });
    var sub = MG.text(s1, { text: 'efectos deterministas', x: cx, y: S.h * 0.75, w: S.w * 0.84, size: 64 * u, weight: 500, align: 'center', font: 'var(--font-body)', color: C.fg });
    if (!NOFX) {
      MG.scramble(tl, title, { at: FX.scramble, dur: 0.9, seed: 3 });
      MG.glow(tl, dot, { at: FX.glow, dur: 0.5, radius: 60 * u, color: C.gold, release: 0.4, hold: 0.2 });
      MG.chroma(tl, title, { at: FX.chroma, dur: 0.5, amount: 16 * u, seed: 8 });
      MG.particles(tl, S, { at: FX.particles, dur: 1.4, count: 80, seed: 5, x: cx, y: S.h * 0.64, spread: 380 * u, size: [8 * u, 18 * u] });
    }
    MG.cue('hit', 0.3); MG.cue('shimmer', FX.glow); MG.cue('tick', FX.chroma); MG.cue('pop', FX.particles);

    /* ── escena 2: rampa de tiempo (una barra cruza en 2 s de origen, a cámara lenta en el medio) ── */
    var s2 = S.scene('dos');
    var lab = MG.text(s2, { text: 'RAMPA', x: cx, y: S.h * 0.22, w: S.w * 0.88, size: 170 * u, weight: 800, align: 'center', font: 'var(--font-display)', color: C.fg });
    var track = MG.box(s2, { x: S.w * 0.1, y: S.h * 0.5, w: S.w * 0.8, h: 8 * u, bg: 'rgba(244,241,234,.35)' });
    var ball = MG.box(s2, { x: S.w * 0.1, y: S.h * 0.5 - 56 * u, w: 120 * u, h: 120 * u, bg: C.gold, radius: 60 * u });
    var travel = S.w * 0.8 - 120 * u;
    var buildRamp = function (seg) { seg.fromTo(ball, { x: 0 }, { x: travel, duration: 2, ease: 'none', immediateRender: false }, 0); };
    var srcStart = 0.8;                                   // la barra "empieza" 0,8 s después de entrar la escena
    if (NOFX) tl.fromTo(ball, { x: 0 }, { x: travel, duration: 2, ease: 'none', immediateRender: false }, FX.rampAt + srcStart);
    var rampEnd = NOFX ? FX.rampAt + srcStart + 2 : MG.ramp(tl, { at: FX.rampAt + srcStart, from: 0, to: 2, speed: [1, 0.2, 1], build: buildRamp }).end;
    MG.cue('whoosh', FX.rampAt + srcStart);
    MG.transition(tl, s1, s2, { type: NOFX ? 'cut' : 'glitch', at: FX.glitch, dur: 0.5, seed: 4 });
    MG.cue('thud', FX.glitch + 0.25);

    /* ── escena 3: whip-pan y final quieto ── */
    var s3 = S.scene('tres');
    MG.text(s3, { text: 'FIN', x: cx, y: S.h * 0.40, w: S.w * 0.88, size: 260 * u, weight: 800, align: 'center', font: 'var(--font-display)', color: C.fg });
    var whipAt = Math.max(FX.whip, rampEnd + 0.4);
    MG.transition(tl, s2, s3, { type: NOFX ? 'cut' : 'whip-pan', at: whipAt, dur: 0.5, dir: 'left' });
    // un instante en mitad de cada efecto (smoke_test los usa para comparar con/sin efecto y hacia adelante/atrás)
    window.FX_TIMES = { scramble: FX.scramble + 0.25, glow: FX.glow + 0.3, chroma: FX.chroma + 0.2, particles: FX.particles + 0.6, glitch: FX.glitch + 0.25,
                        ramp: FX.rampAt + srcStart + 2.3, whip: whipAt + 0.15 };
    MG.cue('hit', whipAt + 0.25);
    return whipAt + 0.5 + T.hold + 0.5;
  }
};
