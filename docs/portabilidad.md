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
| `dist/motion-studio-chat.md` con secciones «Imágenes del usuario», «Sonido» y «Lo que un chat sin ejecución no puede hacer» | Regenerado con `build.py` | Sin probar con un modelo: falta una corrida en ChatGPT web, Gemini web y claude.ai con una imagen adjunta real |

## No probado (añadido)
- Que un LLM de chat reduzca una imagen a ≤ 800 px antes de incrustarla: la regla está en el prompt, no se comprobó que la cumplan.
- El preview de audio en un navegador con salida de sonido real (Safari exige gesto del usuario; el botón Play lo da, pero no se midió).
