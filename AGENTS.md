# motion-studio — instrucciones para agentes (Codex, Antigravity/Gemini, otros)

Este repositorio contiene skills de motion graphics. **La skill principal está en `skills/motion-studio/SKILL.md`: léela entera y síguela** (flujo, reglas de determinismo, validación). Lo específico de cada agente está en `skills/motion-studio/references/agentes.md`.

- Entorno: `python3 skills/motion-studio/scripts/setup.py` y luego `PY=$(python3 skills/motion-studio/scripts/setup.py --print)`; todos los scripts corren con `$PY -I`.
- Logos con análisis semiótico LogocodeX: `skills/logocodex-motion/SKILL.md`.
- Cambios al skill: `python3 skills/motion-studio/scripts/smoke_test.py` y luego `python3 build.py`. Commits en español.
- El storyboard (paso 2c) se aprueba con la persona antes de escribir código. No inventes cifras ni datos.
- Sin ejecución de comandos (solo chat): `dist/motion-studio-chat.md` y el visor `dist/motion-studio-visor.html`.
