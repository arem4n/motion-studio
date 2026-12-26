# Portabilidad: qué se probó (2026-12-07)

Todo lo nuevo es aditivo: ningún archivo existente cambió salvo un puntero al final de `SKILL.md` y `build.py` (que además arma el visor y el prompt de chat). Claude Code sigue usando `~/.claude/skills/motion-studio` sin diferencias.

| Camino | Prueba | Resultado |
|---|---|---|
| Visor (`dist/motion-studio-visor.html`) | Chromium: carga, seek, cambio de formato, error a propósito | OK. Corregidos 2 fallos propios del visor durante la prueba (clave `_note` y `personalities`) |
| Modo chat, **Codex** (`codex exec`, sin herramientas) | `motion-studio-chat.md` + encargo de un lower third 16:9 → `timeline.js` → pegado en el visor | Cargó sin errores, 5,00 s. Defecto visible: la barra de acento toca el borde superior del nombre (el validador lo habría visto) |
| Modo chat, **Antigravity** (`agy -p`) | Igual | Cargó sin errores, 5,00 s, resultado limpio |
| Flujo completo, **Codex** (leyendo `AGENTS.md`) | setup, SPEC, storyboard, new_project, validate, render | MP4 1920×1080, 5,000 s, 150 cuadros, con audio; 0 FAIL / 0 WARN según su reporte |
| Flujo completo, **Antigravity** | Igual | MP4 1920×1080, 5,03 s, con audio; 0 FAIL y 1 WARN (`continuity`, esperado en un lower third con salida a vacío) |
| `install.py` | HOME falso: codex y antigravity; segunda ejecución | Enlaza, no pisa lo existente |

## No probado
- ChatGPT web, Gemini web y claude.ai (el prompt de chat se probó vía los CLI de Codex y Antigravity sin herramientas, que es equivalente en contenido, no en interfaz).
- Un modelo sin visión en el paso 7 (la guía `agentes.md` dice qué hacer, no se ejecutó).
- Una sola corrida por agente: no mide consistencia entre corridas.
- `smoke_test.py`: no se corrió porque no se tocó el kit, las plantillas ni el validador.
- El storyboard se dio por aprobado en el encargo; no se probó que cada agente se detenga a pedirlo.

## Chat con fotos y sonido (2026-12-26)

| Camino | Prueba | Resultado |
|---|---|---|
| Visor con preview de audio (`dist/motion-studio-visor.html`) | Chromium headless con `AudioContext` sustituido por un contador: ejemplo `blank` (1 `whoosh`), Play 2,5 s; después con «Sonido» apagado | 1 oscilador programado con el sonido encendido, 0 apagado, sin errores de página. **No se oyó nada**: no prueba el timbre, solo que las cues del timeline llegan al visor y se programan |
| Chat puro simulado: `claude -p --tools ""` con `motion-studio-chat.md` como único contexto (sin herramientas, sin skill), 3 encargos | Lower third 16:9; reel 9:16 con logo (2 versiones); el código devuelto se pegó en el visor (Chromium) | Los 3 cargan sin errores (3,42 s / 8,00 s / 8,00 s) y se ven bien. **Hallazgo:** la 1.ª versión pedía incrustar la imagen como data URI y el modelo **la corrompió al re-teclear el base64** (difería desde el carácter 1068 de 2170; imagen cortada). Se cambió el diseño: el LLM nombra el archivo (`(window.ASSETS||{})['logo.png'] \|\| 'assets/logo.png'`) y el visor lo carga con «Imágenes…». Repetido: logo íntegro, sin data URI en el código |
| Gemini web, con el enlace del repo | Sergio le pasó el link de GitHub (2026-12-26) | Leyó el README, pero **no pudo abrir** `raw.githubusercontent.com/.../dist/motion-studio-chat.md` (`URL_FETCH_STATUS_NOT_IN_SEARCH_INDEX`). Responde que no ejecuta el pipeline y ofrece redactar `timeline.js` si se le pega el archivo: coincide con el modo chatbot. Falta probar con el archivo adjunto o pegado |
| ChatGPT web (según lo que pegó Sergio, 2026-12-26) | Encargo de una animación anatómica vectorial de 15 s | Entendió el modo chatbot: dijo que no puede ejecutar `render.py` ni generar el MP4 y que prepararía el `timeline.js` para reproducirlo y renderizarlo después; propuso animación vectorial sin imágenes externas y sonido diseñado. **Solo es la respuesta de intención: el `timeline.js` que escriba no se ha cargado en el visor.** Gemini web respondió algo similar |
| claude.ai | Sin acceso a esa interfaz | **Sin probar.** El prompt va por texto plano (26 KB, ~6 k tokens) y el visor es un HTML local, así que no depende de la interfaz, pero la calidad del código que devuelva cada modelo no está medida |

## No probado (añadido)
- Una sola corrida por encargo y un solo modelo (el de Claude Code): no mide consistencia ni a ChatGPT/Gemini.
- El preview de audio en un navegador con salida de sonido real (Safari exige gesto del usuario; el botón Play lo da, pero no se midió).
