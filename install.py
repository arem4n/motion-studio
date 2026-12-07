#!/usr/bin/env python3
"""Instala (enlaza) la skill en un agente, sin copiar ni mover nada: la fuente sigue siendo skills/<nombre>.

    python3 install.py --target codex|antigravity|claude [--skill motion-studio] [--copy]

Por defecto crea un enlace simbólico (un cambio en el repo se ve al instante). --copy copia la carpeta. No pisa nada que ya exista."""
import argparse, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent
DEST = {"codex": "~/.codex/skills", "antigravity": "~/.gemini/skills", "claude": "~/.claude/skills"}
a = argparse.ArgumentParser(); a.add_argument("--target", required=True, choices=DEST); a.add_argument("--skill", default="motion-studio"); a.add_argument("--copy", action="store_true")
a = a.parse_args()
src = ROOT / "skills" / a.skill
if not (src / "SKILL.md").is_file():
    raise SystemExit(f"{src} no es una skill")
d = pathlib.Path(DEST[a.target]).expanduser(); d.mkdir(parents=True, exist_ok=True)
t = d / a.skill
if t.exists() or t.is_symlink():
    raise SystemExit(f"{t} ya existe: no lo piso. Bórralo tú si quieres reemplazarlo.")
shutil.copytree(src, t, ignore=shutil.ignore_patterns("__pycache__")) if a.copy else t.symlink_to(src)
print(f"{t} {'copiado' if a.copy else '→ ' + str(src)}")
