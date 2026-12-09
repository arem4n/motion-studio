# Qué prueba y qué NO prueba cada check

Fuente: `scripts/validate.py` y `scripts/entity_qa.py` (leídos el 2026-12-08). Cada fila sale del código; lo que no se pudo confirmar leyéndolo ni ejecutándolo dice **sin verificar**. «Instantes quietos» = muestras de 0,1 s cuyo cambio medio respecto de la anterior es < 0,03 (si hay menos de 3, < 0,15); se usan hasta ~12 más el último cuadro.

**Cuántos son.** `validate.py` tiene 19 checks con nombre, más `page-errors` (solo aparece si la página lanzó errores). En una escena 2D normal corren **15**: no corren `framing` (solo con `MG.inFrame`/`data-in-frame`), `three-framing` ni `three-size` (solo con 3D) y `rhythm` (solo con ≥ 3 tomas). Por eso el README y `smoke_test.py` hablan de 14–15 y el docstring enumera 19.

## validate.py

| Check | Qué mide | Umbral | Qué NO garantiza | Falsos positivos / negativos conocidos |
|---|---|---|---|---|
| `lint` | Busca con expresiones regulares, **solo en `scene.html` y `timeline.js`**, `Math.random`, `Date.now`/`new Date`/`performance.now`, `requestAnimationFrame`/`setTimeout`/`setInterval`, `repeat:-1` (FAIL); callbacks (`onComplete`…, `.call(`), `gsap.ticker`, `ScrollTrigger`/`Draggable`/`Observer` (WARN) | cualquier coincidencia | No mira `lib/mg.js`, `vendor/` ni otros archivos que la escena importe; no ve llamadas indirectas (`window['Date']`) | **Falso positivo:** `Array.prototype.forEach.call(` salta como WARN (usa `Array.from(...).forEach`). Por ser regex tampoco distingue comentarios: un comentario con `Date.now` daría FAIL (sin verificar) |
| `random-access` | 8 instantes `D·(i+0,5)/8` renderizados hacia adelante y luego hacia atrás: ¿salen iguales? | FAIL si > 0,01 % de los píxeles difiere (> 16 en algún canal) | **No** demuestra que todos los fotogramas sean deterministas, ni que dos procesos distintos den lo mismo (eso lo cubre `smoke_test.py` con hashes de fotogramas, solo sobre la plantilla `blank`) | Detecta estado que depende del orden del seek; no detecta dependencia del reloj que cambie entre cargas de página |
| `hook` | Primer instante en que la imagen cambia (diferencia media > 0,4 contra el primer cuadro, gris a 1/4 de resolución, cada 0,1 s) | WARN si es > 0,6 s o nunca | No dice que el cambio sea un buen gancho; un parpadeo mínimo cuenta | El grano se oculta y `MG.boil` se congela antes de medir. Cambios menores que 0,4 de media no cuentan aunque se vean (sin verificar con casos reales) |
| `end-hold` | Los últimos 0,5 s no cambian (diferencia media < 0,15) | WARN si algo se mueve | No dice que el mensaje final sea legible | Un movimiento muy sutil (< 0,15 de media) pasa por quieto |
| `static-stretch` | Tramo más largo con diferencia < 0,02 entre muestras | WARN si > 2,5 s | No distingue pausa de lectura (buena) de pantalla muerta | Una pausa deliberada larga da WARN (se justifica en la entrega) |
| `safe-area` | Textos y formas en instantes quietos dentro de los márgenes (retrato: 6 % lados, 10 % arriba, 14 % abajo; horizontal 5 %) | FAIL al salirse (1 px de tolerancia) | No mide el canvas 3D; ignora elementos con opacidad efectiva < 0,6; formas ≥ 90 % del ancho no cuentan | Solo juzga instantes quietos: un texto que sale de zona durante un movimiento no se ve. `MG.allow(el,'safe-area')` lo exime y queda anotado |
| `text-size` | Tamaño de fuente CSS del texto más pequeño visible | WARN si < 2,8 % del lado corto | Mide `font-size` calculado: **no** aplica escalas de `transform` (un texto reducido con `scale` no se detecta; sin verificar con un caso real) | Texto decorativo pequeño a propósito da WARN (`MG.allow(el,'text-size')`) |
| `contrast` | Mediana del color de un anillo de 3 px fuera de la caja del texto (de la captura) contra el color CSS del texto | < 3:1 en texto grande (≥ 4 % del lado corto) o < 4,5:1 en el resto → WARN; FAIL si < 2:1 | Usa el color CSS, sin la opacidad del texto; no cubre degradados ni fotos bajo el texto (el anillo es solo el borde) | Si hay un disco detrás, la caja del texto debe ser más estrecha que el disco y el borde del disco no puede ser del color de la letra (falsos positivos ya vistos) |
| `text-overlap` | Dos textos visibles cuyas cajas se solapan en instantes quietos | FAIL si el solape es > 15 % del área del más pequeño | No ve texto tapado por formas, imágenes o 3D, ni texto que se pisa solo durante un movimiento | Descuenta el relleno invisible de las máscaras de `MG.text` (`split`); ve dos textos apilados en la misma escena |
| `text-wrap` | Etiqueta corta (≤ 4 palabras, sin salto explícito) que se parte en 2+ líneas o desborda su caja | WARN | No juzga textos largos que se parten bien | Una etiqueta partida a propósito (sin `\n`) da WARN |
| `text-gap` | Tramo sin texto visible entre el primer texto y el final (muestreo cada 0,25 s) | WARN si > 1,0 s | No distingue un hueco intencional de uno por error | Una pausa visual deliberada da WARN |
| `audio-cues` | Que exista al menos una `MG.cue` | WARN si no hay ninguna | **No** comprueba que cada golpe visual tenga su señal ni que coincida en el cuadro | Una pieza muda a propósito da WARN |
| `continuity` | En cada frontera (la mayoría de lo visible desaparece en ~0,8 s, o una `MG.transition`) ¿algo sobrevive moviéndose > 30 px o escalando > 1,15? | WARN si lo que se lleva de una frontera a otra es < 50 % | No juzga la calidad del traslado; sin fronteras da PASS | Cortes duros legítimos y la tarjeta final cuentan como «reemplazo»; algo que baja de 0,5 de opacidad parece «corte» (atenúa a ≥ 0,55) |
| `rhythm` | Largo de las tomas entre fronteras | WARN si la más larga < 3× la más corta; solo corre con ≥ 3 tomas | Depende de que `continuity` detecte bien las fronteras | Heredado de `continuity` |
| `fast-move` | Mayor desplazamiento del centro de un elemento entre dos cuadros consecutivos (muestras cada 0,2 s, en píxeles de salida) | WARN si > 80 px/cuadro | Solo ve los instantes muestreados: una ráfaga entre muestras puede escaparse; no mide el 3D | Sin `--shutter` un movimiento rápido se ve como copias; por eso avisa |
| `read-time` | Textos de ≥ 5 palabras: tiempo en pantalla frente a `caracteres/15 + 1,5 s` | WARN si es menor (no cuenta lo que termina en los últimos 0,3 s) | La fórmula es una regla práctica, no una medición de lectura real (sin verificar contra espectadores) | Se salta lo que la voz dice en ese momento si hay `window.WORDS` |
| `framing` | Elementos marcados con `MG.inFrame` no salen del cuadro | FAIL | Solo lo marcado | No corre si nada está marcado |
| `three-framing` | Un objeto 3D cortado por el borde en un instante quieto (proyecta los vértices reales) | FAIL | No ve texto tapado por geometría 3D ni defectos de dibujo; ignora suelo/sombras y lo marcado con `userData.crop=true` | Si three.js está cargado pero no llega ningún objeto, avisa con WARN en vez de pasar en silencio |
| `three-size` | Mayor ocupación del 3D en cuadros quietos | WARN si el héroe nunca pasa del 30 % del lado mayor | No dice si la composición es buena | Una pieza que termina con el 3D fuera a propósito se evalúa por el cuadro más grande |
| `page-errors` | Errores de página al cargar | FAIL | — | Solo aparece si hay errores |

Todo lo anterior **no sustituye mirar la hoja de contactos**: el validador no ve texto tapado por geometría 3D, etiquetas sobre un objeto del canvas ni dibujos defectuosos.

## entity_qa.py

Mide cada elemento (`.mg-text`, `.mg-box`, `.mg-shape`, `.mg-img`, `svg` y todo con `data-entity`) en **cada fotograma**, solo con el DOM.

| Veredicto | Qué mide | Umbral | Nivel | Qué NO garantiza |
|---|---|---|---|---|
| `EMPTY` | Nunca fue visible (opacidad < 0,05, `visibility:hidden`/`display:none` o caja < 2 px) | — | FAIL si el elemento tiene `data-entity`, si no WARN | Que lo visible se vea bien |
| `OFFSCREEN` | Fue visible pero su caja nunca tocó el cuadro | — | igual | — |
| `TELEPORT` | Salta > 25 % del lado corto en un solo fotograma estando visible en ambos | 25 % | WARN | Un corte duro con cambio de visibilidad no cuenta; un salto legítimo a propósito da WARN |
| `FROZEN` | Con `data-entity` + `data-expect="moves"`: > 1 s visible sin cambiar de caja (relativa al mundo) ni de opacidad | 1 s | FAIL | Solo se juzga lo que declaras; sin la declaración no corre |

No ve texto tapado por geometría 3D. Los fondos a cuadro completo (> 80 % del área) no se consideran actores.

## Lo que ningún check mide
Calidad estética, coherencia de marca, que el sonido sea bueno (aquí no se escucha ni se analiza el audio, ni las muestras ni la síntesis), que el mensaje se entienda, ni que el render final sea idéntico entre máquinas distintas (sin verificar; entre dos renders en esta máquina lo cubre `smoke_test.py`, sección 2b).
