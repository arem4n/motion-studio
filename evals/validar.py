#!/usr/bin/env python3
"""Comprueba el formato de evals/casos/*.json y la cobertura mínima por skill (≥1 positivo, ≥2 negativos). No ejecuta ningún agente."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
skills = {p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()}
cuenta, errores = {s: [0, 0] for s in skills}, []
for f in sorted((ROOT / "evals" / "casos").glob("*.json")):
    try:
        c = json.loads(f.read_text())
    except ValueError as e:
        errores.append(f"{f.name}: JSON inválido ({e})"); continue
    if set(c) != {"skill", "prompt", "activa", "porque"} or not isinstance(c["activa"], bool) or not c["prompt"].strip():
        errores.append(f"{f.name}: debe tener skill, prompt (no vacío), activa (true/false) y porque"); continue
    if c["skill"] not in skills:
        errores.append(f"{f.name}: skill desconocida {c['skill']!r}"); continue
    cuenta[c["skill"]][0 if c["activa"] else 1] += 1
for s, (pos, neg) in sorted(cuenta.items()):
    print(f"{s}: {pos} positivo(s), {neg} negativo(s)")
    if pos < 1 or neg < 2:
        errores.append(f"{s}: necesita ≥1 positivo y ≥2 negativos")
print("\n".join(errores) if errores else "OK")
sys.exit(1 if errores else 0)
