# Showreel / reel de portafolio

Cómo estructurar un reel que presenta a una persona o marca (capacidades + evidencia + cierre). La fuente es un análisis informal de un «Demo reel 2022» de 93 s: **sus tiempos no están verificados**, así que aquí no hay segundos fijos, solo proporciones que se ajustan. Con clips de video o voz en off, el motor es **Remotion** (`references/router.md`): `render.py` no maneja video de entrada; los bloques de motion siguen siendo GSAP dentro de ese montaje.

## 1. Qué pedir antes de escribir nada
Si falta algo, deja el marcador visible `(indicar)`; no inventes cifras, clientes ni cargos.

| Entrada | Detalle |
|---|---|
| Perfil o marca | Nombre, rol, una línea de propuesta |
| Objetivo | Qué debe hacer quien lo ve (contratar, escribir, seguir) → decide el CTA |
| Duración | Total en segundos; un reel de portafolio suele ser corto, pero no hay un número verificado: pídelo |
| Formato | 16:9, 9:16 o 1:1 (`references/formats.md`; la misma escena sirve en varios con `scripts/formats.py`) |
| Paleta | 2–3 colores + neutros; si hay logo o captura, mídelos con `measure_palette.py`, no los adivines |
| Tipografía | Máximo 2 familias (`@fontsource`) |
| Inventario de clips | Una fila por clip: archivo, categoría (p. ej. tipografía, datos, 3D, marca), **rol narrativo** (gancho, capacidad, evidencia, cierre), duración útil, si trae audio propio |

## 2. Cuatro actos con rangos ajustables
Los porcentajes son **puntos de partida**; se normalizan a 100 % (si tus rangos suman 110, cada uno se divide por 1,10). Elige un valor dentro de cada rango según el material.

| Acto | Rango | Qué hace |
|---|---|---|
| 1. Hook | 8–15 % | Quién eres y la mejor imagen, en el primer segundo y medio; el primer cambio visible antes de 0,6 s |
| 2. Capacidades | 30–40 % | Qué sabes hacer: una capacidad por tramo, cada una con su categoría de clip |
| 3. Evidencia | 25–35 % | Prueba: proyectos, clientes, números **dados por el usuario** |
| 4. Cierre + CTA | 12–25 % | Quién y cómo contactar. Un cierre largo (hasta ~25 %) es válido si es un **logofolio** (rejilla de logos de clientes); si no lo es, quédate en la parte baja del rango |

Comprueba que la toma más larga no sea menos de 3× la más corta (`rhythm` de `validate.py`): demasiado parejo suena a metrónomo.

## 3. Reglas de dirección
- **Alterna densidad**: un tramo con mucho motion, luego un plano limpio donde el ojo descansa. Un tercio del tiempo en pausa (`direction.md`).
- **Lower thirds breves**, de alto contraste (≥ 4,5:1), en zona segura, con un tiempo mínimo en pantalla para leerse: `caracteres/15 + 1,5 s` (la misma regla de `read-time`). Una línea, no una frase.
- **Transiciones motivadas**: cada corte responde a algo (el cambio de clip, un golpe de la música, un gesto del movimiento anterior); algo del plano anterior debe sobrevivir al corte y transformarse (`continuity`). Si hay música, corta en el compás, no entre compases.
- **Un elemento héroe a la vez** y el final quieto ≥ 0,5 s.

## 4. Regla de movimiento
Las curvas de aceleración y frenado las define la **personalidad elegida** (`assets/personalities.json`: `T.ease.in/out/move/pop`, tiempos con `T.d()`). Evita el movimiento lineal salvo intención explícita (p. ej. un letrero que corre a velocidad constante): una pieza con todas las curvas lineales se lee como máquina.

## 5. Plantilla
`assets/templates/showreel/` (formato `showreel` de `new_project.py`): los cuatro actos con duración total y proporciones en un bloque `BRIEF` al inicio, con marcadores `(indicar)` y paneles en lugar de clips. Es estructura, no estilo: complétala con el SPEC de `references/spec.md`.
