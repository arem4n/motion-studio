/*
 * SHOWREEL — portafolio en 4 actos: hook → capacidades → evidencia → cierre + CTA. Estructura, no estilo: sin clips (paneles marcados).
 * Edita BRIEF (contenido, duración total y proporciones). Las proporciones se NORMALIZAN a 100 %: cambia una y las demás se ajustan.
 * Un solo elemento (la barra de acento) cruza los cuatro actos y se transforma en cada corte: eso es lo que sobrevive al corte.
 * Todo dato dudoso va como (indicar): no inventes clientes, cifras ni cargos. Con clips de video o voz usa Remotion (references/router.md).
 */
window.SCENE = {
  bg: '#0c0c0f',
  build: function (MG, T, S, tl) {
    var u = Math.min(S.w, S.h) / 1080, d = T.d, cx = S.w / 2, stack = S.w / S.h < 1.3;   // vertical y casi cuadrado: paneles apilados; horizontal: en fila
    var BRIEF = {
      name: 'Nombre\nApellido',                                                       // el salto de línea es a propósito (nombre largo en 2 líneas)
      role: 'Motion designer',
      caps: ['Tipografía cinética', 'Datos animados', 'Identidad de marca'],      // 3 capacidades, una por panel
      proof: '(indicar)',                                                           // una cifra o hecho dado por el usuario
      proofLabel: 'proyectos entregados',
      clients: ['(cliente)', '(cliente)', '(cliente)', '(cliente)', '(cliente)', '(cliente)'],   // logofolio del cierre
      cta: 'tuweb.com',
      total: 24,                                                                    // segundos
      acts: { hook: 0.12, caps: 0.38, proof: 0.30, close: 0.20 }                    // proporciones; se normalizan a 1
    };
    var C = { fg: '#f4f1ea', accent: '#ff4d2e', muted: 'rgba(244,241,234,.72)', panel: '#1b1b21', ink: '#0c0c0f' };

    /* ── tiempos de los actos: normalizados a 100 % ── */
    var sum = BRIEF.acts.hook + BRIEF.acts.caps + BRIEF.acts.proof + BRIEF.acts.close, tt = [0], acc = 0;
    ['hook', 'caps', 'proof', 'close'].forEach(function (k) { acc += BRIEF.acts[k] / sum; tt.push(acc * BRIEF.total); });
    var readTime = function (s) { return Math.max(1.6, s.length / 15 + 1.5); };   // misma regla que read-time de validate.py

    var sc = S.scene('reel'); MG.show(tl, sc, 0);
    var group = function () { var g = MG.box(sc, { x: 0, y: 0, w: S.w, h: S.h }); tl.set(g, { autoAlpha: 0 }, 0); return g; };
    var show = function (g, a, b) { tl.set(g, { autoAlpha: 1 }, a); if (b !== null) tl.set(g, { autoAlpha: 0 }, b); };
    /* ── la barra: aparece en el hook y se transforma en cada acto (nunca desaparece) ── */
    var bar = MG.box(sc, { x: cx - 170 * u, y: S.h * 0.56, w: 340 * u, h: 12 * u, bg: C.accent, radius: 6 * u, css: 'transform-origin:0 50%' });
    tl.set(bar, { scaleX: 0 }, 0);

    var gH = group(), gC = group(), gP = group(), gX = group();

    /* ── acto 1 · hook: nombre y rol ── */
    show(gH, 0, tt[1] - d(0.35));
    var nm = MG.text(gH, { text: BRIEF.name, x: cx, y: S.h * 0.44, w: S.w * 0.88, size: 150 * u, weight: 800, align: 'center', valign: 'middle', lh: 0.95,
      font: 'var(--font-display)', split: 'words', color: C.fg });
    var rl = MG.text(gH, { text: BRIEF.role, x: cx, y: S.h * 0.62, w: S.w * 0.8, size: 64 * u, weight: 500, align: 'center', valign: 'middle',
      font: 'var(--font-body)', color: C.muted });
    MG.in(tl, nm, { how: 'mask', at: 0.2, dur: d(0.7), stagger: d(0.1), ease: T.ease.in }); MG.cue('hit', 0.2 + d(0.12));
    tl.to(bar, { scaleX: 1, duration: d(0.5), ease: T.ease.in }, 0.2 + d(0.4));
    MG.in(tl, rl.el, { how: 'rise', at: 0.2 + d(0.8), dur: d(0.5), ease: T.ease.in });

    /* ── acto 2 · capacidades: tres paneles de clip con un rótulo corto cada uno ── */
    show(gC, tt[1], tt[2] - d(0.35));
    var n = BRIEF.caps.length, gap = 28 * u, areaT = S.h * 0.14, areaB = S.h * 0.86;
    var pw = stack ? S.w * 0.84 : (S.w * 0.88 - gap * (n - 1)) / n, ph = stack ? (areaB - areaT - gap * (n - 1)) / n : S.h * 0.5;
    var capStep = (tt[2] - tt[1] - d(0.9)) / n;
    BRIEF.caps.forEach(function (label, i) {
      var px = stack ? cx - pw / 2 : S.w * 0.06 + i * (pw + gap), py = stack ? areaT + i * (ph + gap) : S.h * 0.22;
      var p = MG.box(gC, { x: px, y: py, w: pw, h: ph, bg: C.panel, radius: 18 * u });
      var tag = MG.text(gC, { text: 'CLIP ' + (i + 1), x: px + pw / 2, y: py + ph * 0.38, w: pw * 0.8, size: 56 * u, weight: 700, align: 'center', valign: 'middle',
        font: 'var(--font-display)', color: C.muted });
      var lt = MG.box(gC, { x: px + 24 * u, y: py + ph - 96 * u, w: Math.min(pw - 48 * u, (label.length * 30 + 70) * u), h: 68 * u, bg: C.accent, radius: 10 * u });
      var lx = MG.text(gC, { text: label, x: px + 24 * u + 35 * u, y: py + ph - 62 * u, w: pw - 90 * u, size: 38 * u, weight: 700, align: 'left', valign: 'middle',
        font: 'var(--font-body)', color: C.ink });
      var at = tt[1] + d(0.2) + i * capStep;
      tl.set([p, tag.el, lt, lx.el], { autoAlpha: 0 }, 0);
      tl.to([p, tag.el], { autoAlpha: 1, duration: d(0.5), ease: T.ease.in }, at);
      tl.to([lt, lx.el], { autoAlpha: 1, duration: d(0.3), ease: T.ease.in }, at + d(0.45));
      tl.to([lt, lx.el], { autoAlpha: 0, duration: d(0.25), ease: T.ease.out }, at + d(0.45) + readTime(label));
      MG.cue('pop', at + d(0.1));
    });
    MG.morph(tl, bar, { x: S.w * 0.06, y: S.h * 0.105, w: S.w * 0.88, h: 10 * u, radius: 5 * u }, { at: tt[1] - d(0.9), dur: d(1.2), ease: T.ease.move });
    MG.cue('whoosh', tt[1] - d(0.35), { dur: d(0.5) });

    /* ── acto 3 · evidencia: una cifra dada por el usuario y su etiqueta (plano limpio: descanso tras los paneles) ── */
    show(gP, tt[2], tt[3] - d(0.35));
    var big = MG.text(gP, { text: BRIEF.proof, x: cx, y: S.h * 0.44, w: S.w * 0.92, size: 128 * u, weight: 800, align: 'center', valign: 'middle',
      font: 'var(--font-display)', split: 'words', color: C.fg });
    var lab = MG.text(gP, { text: BRIEF.proofLabel, x: cx, y: S.h * 0.60, w: S.w * 0.8, size: 60 * u, weight: 500, align: 'center', valign: 'middle',
      font: 'var(--font-body)', color: C.muted });
    MG.morph(tl, bar, { x: cx - 170 * u, y: S.h * 0.52, w: 340 * u, h: 12 * u, radius: 6 * u }, { at: tt[2] - d(0.9), dur: d(1.2), ease: T.ease.move });
    MG.in(tl, big.el, { how: 'pop', at: tt[2] + d(0.2), dur: d(0.6), ease: T.ease.pop }); MG.cue('thud', tt[2] + d(0.3));
    MG.in(tl, lab.el, { how: 'rise', at: tt[2] + d(0.7), dur: d(0.5), ease: T.ease.in });
    // el plano limpio no se queda muerto: un pulso suave cada ~2 s (el ojo no lo lee como pantalla congelada)
    for (var k = 1; tt[2] + 1.8 * k < tt[3] - 1.0; k++) { MG.emph(tl, big.el, { how: 'pulse', at: tt[2] + 1.8 * k, scale: 1.04 }); MG.cue('tick', tt[2] + 1.8 * k, { gain: 0.5 }); }

    /* ── acto 4 · cierre: logofolio y CTA; la barra se vuelve el botón ── */
    show(gX, tt[3], null);
    var cols = stack ? 2 : 3, rows = Math.ceil(BRIEF.clients.length / cols), cw = (S.w * 0.84 - gap * (cols - 1)) / cols, chH = 110 * u;
    BRIEF.clients.forEach(function (c, i) {
      var cxp = S.w * 0.08 + (i % cols) * (cw + gap), cyp = S.h * 0.18 + Math.floor(i / cols) * (chH + gap);
      var chip = MG.box(gX, { x: cxp, y: cyp, w: cw, h: chH, bg: C.panel, radius: 14 * u });
      var ct = MG.text(gX, { text: c, x: cxp + cw / 2, y: cyp + chH / 2, w: cw * 0.9, size: 40 * u, weight: 600, align: 'center', valign: 'middle', font: 'var(--font-body)', color: C.muted });
      tl.set([chip, ct.el], { autoAlpha: 0 }, 0);
      tl.to([chip, ct.el], { autoAlpha: 1, duration: d(0.35), ease: T.ease.in }, tt[3] + d(0.3) + i * d(0.1));
    });
    var pillW = 700 * u, pillH = 150 * u, pillY = S.h * 0.18 + rows * (chH + gap) + 90 * u;
    var cta = MG.text(gX, { text: BRIEF.cta, x: cx, y: pillY + pillH / 2, w: pillW, size: 60 * u, weight: 800, align: 'center', valign: 'middle', font: 'var(--font-body)', color: C.ink });
    tl.set(cta.el, { autoAlpha: 0 }, 0);
    var m3 = MG.morph(tl, bar, { x: cx - pillW / 2, y: pillY, w: pillW, h: pillH, radius: pillH / 2 }, { at: tt[3] - d(0.9), dur: d(1.2), ease: T.ease.move });
    tl.to(cta.el, { autoAlpha: 1, duration: d(0.4), ease: T.ease.in }, m3);
    MG.cue('pop', m3 + d(0.1)); MG.cue('shimmer', m3 + d(0.5), { gain: 0.7 });
    MG.emph(tl, bar, { how: 'pulse', at: m3 + d(1.4), scale: 1.05 }); MG.cue('shimmer', m3 + d(1.4), { gain: 0.6 });   // el botón respira una vez; el final queda quieto

    MG.grain(S, { opacity: 0.14 }); MG.vignette(S, { strength: 0.35 });
    return BRIEF.total + 0.1;
  }
};
