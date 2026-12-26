# Usar motion-studio en cualquier agente o chat

Una sola copia de la skill, tres formas de usarla. **Ninguna reemplaza a otra**: Claude Code sigue funcionando exactamente igual.

| Dónde | Qué puede hacer | Cómo se instala |
|---|---|---|
| **Claude Code** | Flujo completo (setup, validar, render MP4 con audio) | `~/.claude/skills/motion-studio` (ya está) |
| **Codex CLI** | Flujo completo | `python3 install.py --target codex` → `~/.codex/skills/motion-studio` (o `AGENTS.md` del repo) |
| **Antigravity / Gemini CLI** | Flujo completo | `python3 install.py --target antigravity` → `~/.gemini/skills/motion-studio` |
| **Chat sin ejecución** (ChatGPT, Gemini web, claude.ai sin código) | El LLM escribe `timeline.js`; se ve en el **visor** (un HTML, doble clic). Sin audio ni MP4 | `dist/motion-studio-chat.md` (pegar como instrucciones) + `dist/motion-studio-visor.html` |
| claude.ai con skills | Igual que el chat, más la skill | subir `dist/motion-studio.skill` |

## Si el agente puede ejecutar comandos
Sigue `SKILL.md` tal cual. Dos pasos mencionan herramientas de Claude Code; en otros agentes se hace así:
- **Paso 7, mirar la hoja de contactos**: abre `hoja.png` con la herramienta de imagen del agente. Si el modelo **no ve imágenes**, no omitas el paso: trabaja con `report.json` (cada check con su cifra), di en la entrega que no se revisó a ojo y pide que alguien mire la hoja.
- **Paso 9, entregar**: si no hay herramienta de envío de archivos, da las rutas completas del MP4 y de la hoja.
- Si el agente no tiene `AskUserQuestion` o similar, el storyboard del paso 2c se muestra en texto y se espera la respuesta en el chat.

## Si no hay ejecución (modo chat)
1. Dale al LLM el contenido de `dist/motion-studio-chat.md` (instrucciones del sistema, proyecto, o primer mensaje).
2. Pide la pieza. Él devuelve **un solo bloque** con `window.SCENE = {…}` (un `timeline.js`).
3. Abre `dist/motion-studio-visor.html`, pega el bloque, **Cargar**. Se ve en 9:16, 16:9, 1:1 o 4:5; ◀ ▶ avanza cuadro a cuadro.
4. Si algo falla, el visor muestra el error: pégaselo al LLM.
5. Para MP4 con sonido y validación: copia ese `timeline.js` a un proyecto (`new_project.py`) y usa `validate.py` + `render.py` en una máquina con Python.
   Si la pieza lleva imágenes incrustadas como data URI (`MG.image` con `src: "data:…"`), guarda cada original en `assets/` con el nombre que dice el comentario sobre esa línea y cambia el `src` por la ruta (`sed -i 's#src: "data:[^"]*"#src: "assets/logo-cliente.png"#' timeline.js` si hay una sola imagen). Ahí también sí funcionan `measure_palette.py` sobre la foto y el audio real.
6. El visor reproduce las `MG.cue` con timbres sintéticos aproximados (interruptor «Sonido»): sirve para sentir el ritmo, no para juzgar el sonido final, que usa muestras CC0 y master a −14 LUFS.

Límites del modo chat (dichos sin adornos): no hay validador (el LLM no puede medir contraste, zonas seguras ni lectura), ni sonido, ni exportación; y las fuentes son las del sistema. El LLM debe seguir las reglas de determinismo del chat-prompt: si no las cumple, el visor puede verse bien pero el render fallar.

## Probado / no probado
Ver `docs/portabilidad.md` en el repositorio (qué se corrió en cada plataforma y con qué resultado).
