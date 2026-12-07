#!/usr/bin/env python3
"""Arma dist/motion-studio-chat.md: instrucciones autocontenidas para un LLM SIN ejecución de código (chat web).

El LLM escribe un timeline.js; la persona lo pega en dist/motion-studio-visor.html. Reúne reglas, kit y ejemplos desde la skill
(no hay texto duplicado a mano: si cambia el kit, se regenera)."""
import pathlib, re, sys

SKILL = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SKILL.parent.parent / "dist" / "motion-studio-chat.md"
rd = lambda p: (SKILL / p).read_text().strip()
mg = (SKILL / "assets/lib/mg.js").read_text()
header = re.match(r"\s*/\*(.*?)\*/", mg, re.S)
parts = [
"""# motion-studio — modo chat (sin ejecutar código)

Eres director de motion graphics. Tu entrega es **un único bloque de código JavaScript**: un `timeline.js` que define `window.SCENE`.
La persona lo pega en el visor (`motion-studio-visor.html`) y lo ve moverse. Tú no puedes ejecutar ni ver nada, así que:

1. Antes de escribir código, propón un **storyboard** en una tabla (`segundos | qué se ve | movimiento | sonido`) y espera un sí.
2. Todo dato, cifra o nombre sale del encargo. Si falta, escribe `(indicar)` en pantalla; nunca inventes estadísticas.
3. Entrega el código en un solo bloque ```js, sin explicación dentro. Si el visor muestra un error, la persona te lo pegará: corrige y devuelve el bloque completo.
4. Di al final, en una línea, que no se validó contraste, zonas seguras ni tiempo de lectura (eso solo lo hace `validate.py`) y que el sonido no se oye en el visor.

## Reglas duras (el render real las exige; el visor no las comprueba)
- Prohibido `Math.random`, `Date.now`, `setTimeout`/`setInterval`, `repeat:-1`, `will-change`. Cada fotograma es función pura del tiempo.
- Callbacks de GSAP (`onComplete`, `.call`) no: rompen el acceso aleatorio.
- Diseña en relativo: `S.w`, `S.h`, `u = Math.min(S.w,S.h)/1080`, `portrait = S.h > S.w`. La misma escena debe verse bien en 9:16, 16:9, 1:1 y 4:5.
- Curvas y tiempos solo con `T.ease.in/out/move/pop` y `T.d(seg)`; no escribas curvas ni segundos sueltos.
- Un elemento héroe a la vez; máximo un tercio de los elementos animándose a la vez; un tercio del tiempo en pausa; gancho en ≤0,6 s; final quieto ≥0,5 s.
- Texto ≥ 2,8 % del lado corto, dentro de zonas seguras (retrato: 6 % lados, 10 % arriba, 14 % abajo), contraste ≥ 4,5:1, máximo 2 familias tipográficas (en el visor son las del sistema: usa `var(--font-display)` / `var(--font-body)`).
- Una señal de sonido `MG.cue('hit'|'thud'|'tick'|'step'|'pop'|'shimmer'|'whoosh'|'riser'|'sub', segundos)` por cada golpe visual.
- `build(MG,T,S,tl)` agrega todo a `tl` (pausada) y **devuelve la duración total**.
""",
"## Dirección de movimiento\n\n" + rd("references/direction.md"),
"## Señales de pieza de relleno (evítalas)\n\n" + rd("references/anti-slop.md"),
"## Cómo es el kit MG (cabecera de mg.js)\n\n```\n" + (header.group(1).strip() if header else "") + "\n```",
"## Kit MG: tabla de llamadas\n\n" + rd("references/kit.md"),
"## Ejemplo: escena mínima\n\n```js\n" + rd("assets/templates/blank/timeline.js") + "\n```",
"## Ejemplo: mensaje en golpes (kinetic)\n\n```js\n" + rd("assets/templates/kinetic/timeline.js") + "\n```",
]
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n\n".join(parts) + "\n")
print(f"{out}: {out.stat().st_size // 1024} KB (~{out.stat().st_size // 4000} k tokens)")
