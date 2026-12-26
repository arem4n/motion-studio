[English](README.en.md) | [Español](README.md)

# motion-studio

<video src="docs/demo/vitrina-web.mp4" autoplay muted loop playsinline width="280"></video>

*Pieza de vitrina hecha con la propia skill (plantilla `kinetic`, 9:16): `docs/demo/vitrina/timeline.js`. Validada sin FAIL ni WARN (`docs/demo/hoja.png`).*

Dos skills de Claude para generar motion graphics en video de forma determinista (cada fotograma es función pura del tiempo: GSAP + Chromium + ffmpeg).

| Skill | Para qué |
|---|---|
| `skills/motion-studio` | Motion graphics generales: tipografía cinética, datos, explicadores, objetos 3D (Three.js), lower thirds, con sonido (muestras CC0 + síntesis) y validación automática. |
| `skills/logocodex-motion` | Animación de logotipos guiada por semiótica LogocodeX (arquetipos, tipomorfía como guía oculta). |

**Fuente única:** `skills/` es la única copia editable. La skill instalada en Claude Code (`~/.claude/skills/motion-studio`) es un enlace simbólico a `skills/motion-studio`, así que no hay nada que sincronizar. `dist/` trae los `.skill` empaquetados; se regeneran con `python3 build.py` después de cualquier cambio (la copia de claude.ai solo se actualiza subiendo de nuevo `dist/motion-studio.skill`).

`dist/` queda listo para instalar. `examples/hermes-sistema-agentes` es el `timeline.js` y el `SPEC.md` del video 3D del sistema de agentes (versión corregida 2026-10-28: 15 perfiles, etiquetas sin solaparse, sin huecos de título).

## Funciona en CLI y en chatbot

| Modo | Dónde | Qué obtienes | Estado de la prueba |
|---|---|---|---|
| **CLI (flujo completo)** | Claude Code, Gemini CLI / Antigravity, Codex CLI | MP4 con sonido, validación automática y hoja de contactos | Probado en Claude Code, Codex y Antigravity (`docs/portabilidad.md`) |
| **Chatbot** | ChatGPT, Gemini web, claude.ai (sin ejecución de código) | El `timeline.js` de la pieza, que ves y oyes (preview sintético) en el visor; las imágenes entran con «Imágenes…». **El MP4 se renderiza después** con `render.py` en una máquina con Python | Probado con un chat simulado sin herramientas y con los CLI sin herramientas; **en Gemini web el enlace no abre** (hay que adjuntar o pegar el archivo); el resto de la ruta, sin probar en las interfaces web reales |

Cómo empezar en cada modo: *CLI* → «Uso rápido» más abajo; *chatbot* → la sección siguiente.

## Uso rápido (motion-studio)
```bash
python3 skills/motion-studio/scripts/setup.py            # una vez: venv privado + Chromium
PY=$(python3 skills/motion-studio/scripts/setup.py --print)   # usa $PY en lugar de python3 abajo
$PY -I skills/motion-studio/scripts/new_project.py --project ./proy --format three --size 1080x1920 --personality premium --fonts bebas-neue:400,inter:500,700
$PY -I skills/motion-studio/scripts/validate.py --scene proy/scene.html --size 1080x1920 --sheet hoja.png
$PY -I skills/motion-studio/scripts/render.py --scene proy/scene.html --out video.mp4 --size 1080x1920
```
`render.py` elige solo cuántos navegadores usar según la RAM libre (≈0,9 GB por navegador a 1080p, ≈2 GB a 4K, dejando 1,5 GB libres).
Requisitos: Python 3, Node/npm, ffmpeg. Lo demás (numpy, scipy, Pillow, playwright + Chromium) lo instala `setup.py`.

Validaciones (`validate.py`: 15 corren siempre sobre una escena 2D y el resto son condicionales —3D, marcas `MG.inFrame`, voz—; el catálogo completo está en el docstring del script): lint de determinismo, acceso aleatorio, gancho, final quieto, tramo estático, zona segura, tamaño, contraste, textos montados, cortes de etiqueta, huecos sin texto, señales de sonido, continuidad, movimiento rápido y tiempo de lectura; más `entity_qa.py` (cada elemento, fotograma a fotograma).

Qué mide cada check, con qué umbral y qué NO garantiza: `skills/motion-studio/references/checks.md`.

Tras cambiar el kit, una plantilla o el validador: `$PY -I skills/motion-studio/scripts/smoke_test.py` (`--matrix` para personalidades y formatos) y luego `python3 build.py`. Si cambia el kit, una plantilla o el validador, re-renderiza la vitrina (`docs/demo/`) y vuelve a correr `validate.py` sobre ella: la demo no puede mostrar nada que el validador marcaría como FAIL. Si cambia `assets/sfx/` o `make_sfx.py`: `$PY -I skills/motion-studio/scripts/audit_sfx.py`.

`docs/` guarda mediciones y material que **no** se empaqueta en el `.skill` (datos de esta máquina y de piezas concretas).

`PIEZAS.md` es la evidencia: qué se publicó, con qué proyecto y qué dijo el validador sobre cada pieza. `docs/validacion-piezas-2026-11-30.md` es la primera corrida de `validate.py` contra material publicado (0 FAIL en las 5 piezas de la serie; 2 FAIL de geometría en dos bloques de cine-espejo).

## Usarlo desde un chat (ChatGPT, Gemini, claude.ai)

El chat no ejecuta código: escribe el `timeline.js` y tú lo ves **en el navegador, sin instalar nada**, en el visor publicado:

**▶ Visor: <https://arem4n.github.io/motion-studio/>** (pega el código del chat y pulsa Cargar; las imágenes, con «Imágenes…»; incluye preview de sonido).

Mensaje de arranque para el chat (copia y pega):

> Lee https://arem4n.github.io/motion-studio/motion-studio-chat.md y úsalo como tus instrucciones. Quiero: <tu pieza>.

Gemini web **no pudo abrir** el enlace `raw.githubusercontent.com` (probado el 2026-12-26: «URL_FETCH_STATUS_NOT_IN_SEARCH_INDEX»); el enlace de GitHub Pages de arriba **no se ha probado todavía** en ningún chat. Si tu chat no lo abre, **adjunta `motion-studio-chat.md` como archivo** (está en el [release](https://github.com/arem4n/motion-studio/releases/latest)) o pega su contenido (26 KB) en el primer mensaje. El MP4 con sonido solo sale de `render.py` en una máquina con Python.

## Dónde corre qué (fotos y audio)

| Entorno | Fotos y audio |
|---|---|
| Claude Code, Gemini CLI / Antigravity (`install.py --target antigravity`), Codex CLI (`install.py --target codex`) | Todo: `measure_palette.py` sobre la foto, `MG.image`, audio real en el MP4 |
| claude.ai con skills | Subir `dist/motion-studio.skill` |
| Chat puro (ChatGPT, Gemini web, claude.ai sin código): `dist/motion-studio-chat.md` + `dist/motion-studio-visor.html` | Fotos: sí; en el visor se cargan con el botón «Imágenes…» y el LLM las nombra, sin copiar sus bytes. Audio: se diseña con `MG.cue` y el visor lo previsualiza con timbres sintéticos aproximados. **MP4: no**, se renderiza en una máquina con Python. Voz, subtítulos y música de archivo: solo con ejecución (`references/agentes.md`) |

## Estado y límites
- Sonido: la parte medible está auditada (`skills/motion-studio/scripts/audit_sfx.py`, informe en `docs/audio-audit/`; 2026-12-26: 0 FAIL, tras corregir clics en `thud` y `tick` y el desfase del pico en `whoosh` y `sub`). **Ninguna persona lo ha escuchado todavía**: la revisión humana está en `docs/audio-audit/review.md`.
- Activación automática: el `description` se reescribió con gatillos coloquiales y en inglés, y la batería de 30 prompts (`docs/eval-activacion.md`, `evals/activacion.py`) dio 18/18 en dos pasadas del `description` actual y 0/6 en distractores (2026-12-26); los pedidos de fotos + música y de voz + subtítulos también van a motion-studio. Solo dos pasadas: la activación no es determinista.
- No hay evaluación comparativa formal (motion-studio contra Remotion a mano, con rúbrica ciega); el diseño está pendiente.
- No exporta a HyperFrames (ver `skills/motion-studio/references/engine.md`).
- Remotion es opcional (clips, voz con subtítulos, varias escenas): `references/router.md`, `remotion.md`, `subtitulos.md`. Su licencia depende del tamaño de la empresa.
- Historial de versiones en GitHub: <https://github.com/arem4n/motion-studio> (público). El instalador `motion-studio.skill` se descarga del release: <https://github.com/arem4n/motion-studio/releases>. `dist/` no se versiona; se regenera con `python3 build.py`.
- Licencia MIT para el código del kit (ver `LICENSE`). Las piezas producidas con él no están cubiertas por esa licencia: cada una tiene su régimen, y los logotipos de terceros son de sus dueños.

Ver `NOTICE.md` para créditos y licencias de terceros.