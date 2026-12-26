# Auditoría de sonido: revisión humana

Lo que mide el programa está en `report.json` (`scripts/audit_sfx.py`). Esto es lo que **solo se oye**.
Escucha `audit.mp4` con auriculares **y** con el altavoz del teléfono (donde se ve la mayoría de los reels), y rellena una fila por señal.

Regenerar la pieza y el informe:

```bash
PY=$(python3 skills/motion-studio/scripts/setup.py --print)
$PY -I skills/motion-studio/scripts/new_project.py --project docs/audio-audit --format blank --size 1920x1080 --personality premium   # solo si faltan scene.html/lib; no pisa timeline.js: guárdalo antes
$PY -I skills/motion-studio/scripts/render.py --scene docs/audio-audit/scene.html --out docs/audio-audit/audit.mp4 --size 1920x1080
$PY -I skills/motion-studio/scripts/audit_sfx.py
```

## Qué preguntarse por señal
1. **Intención**: ¿se lee lo que debe? `hit` = impacto pesado (no un látigo ni un clic); `thud` = golpe corto; `tick` = clic limpio; `step` = pisada; `pop` = gota/aparición; `shimmer` = campana de remate; `whoosh` = barrido; `riser` = tensión que sube y *termina* en el golpe; `sub` = oleaje grave.
2. **Bordes**: ¿crujido al inicio o al final? (el programa descarta saltos de nivel; esto cubre lo que un salto pequeño deja oír).
3. **Máscara**: ¿tapa una voz o una música a −14 LUFS? (probar con la voz y la pista reales de una pieza).
4. **Carácter sintético**: `whoosh`, `riser` y `sub` son síntesis, no muestras. ¿suenan a «sintético barato»? Si sí, reemplazar por muestra CC0 (`assets/sfx/index.json`) o por la biblioteca local (`MOTION_STUDIO_SFX_DIR`).
5. **Sincronía**: ¿el sonido cae con el golpe visual? (el programa mide el pico a ±40 ms de `t`).

## Veredictos (a rellenar por quien escucha)

| Señal | Origen | Automático (2026-12-26) | Intención | Bordes | Sintético barato | Veredicto |
|---|---|---|---|---|---|---|
| hit | muestra CC0 | OK | | | n/a | pendiente |
| thud | muestra CC0 | OK tras fundido de salida | | | n/a | pendiente |
| tick | muestra CC0 | OK tras fundido de entrada | | | n/a | pendiente |
| step | muestra CC0 | OK | | | n/a | pendiente |
| pop | muestra CC0 | OK | | | n/a | pendiente |
| shimmer | muestra CC0 | OK | | | n/a | pendiente |
| whoosh | síntesis | OK (pico corregido, antes +72 ms) | | | | pendiente |
| riser | síntesis | OK | | | | pendiente |
| sub | síntesis | OK (pico corregido, antes +283 ms) | | | | pendiente |

Hasta que las nueve filas tengan veredicto, el paso 9 de `SKILL.md` sigue diciendo que **nadie ha escuchado el audio**.
