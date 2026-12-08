# Evals de activación

Casos simples: un prompt y si la skill indicada **debe** (`"activa": true`) o **no debe** (`false`) activarse. Cada archivo de `casos/` es:

```json
{"skill": "motion-studio", "prompt": "…", "activa": true, "porque": "qué parte de la descripción lo justifica"}
```

Hay 10 casos: motion-studio (2 positivos, 4 negativos) y logocodex-motion (2 positivos, 2 negativos). Los esperados salen de las descripciones
de `SKILL.md` y de la regla del usuario sobre HyperFrames, **no de una medición**.

## Qué se puede verificar hoy
- `python3 evals/validar.py` comprueba que los casos estén bien formados y que cada skill tenga ≥ 1 positivo y ≥ 2 negativos. **No** prueba la activación.
- La activación real depende del agente y de su selector de skills. No hay un ejecutor automático aquí: para probarla, entrega cada `prompt` a un agente con la skill instalada
  y anota si la usó. Resultados medidos: **ninguno todavía** (sin verificar).
