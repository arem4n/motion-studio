#!/usr/bin/env python3
"""Empaqueta cada skill de skills/ en dist/<nombre>.skill (un zip con la carpeta <nombre>/ en la raíz).

    python3 build.py              # todas
    python3 build.py motion-studio

skills/ es la única fuente. ~/.claude/skills/motion-studio es un enlace a skills/motion-studio, así que lo que usa
Claude Code y lo que se empaqueta aquí son los mismos archivos. Ejecuta esto después de cualquier cambio.
"""
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SKIP = {"__pycache__", "node_modules", ".DS_Store", "contact_sheet.png", "validation_report.json"}   # los dos últimos: salidas por defecto de validate.py


def build(name):
    src = ROOT / "skills" / name
    if not (src / "SKILL.md").is_file():
        raise SystemExit(f"{src} no es una skill (falta SKILL.md)")
    out = ROOT / "dist" / f"{name}.skill"
    out.parent.mkdir(exist_ok=True)
    files = sorted(p for p in src.rglob("*") if p.is_file() and not SKIP & set(p.parts) and p.suffix != ".pyc")
    legal = [ROOT / f for f in ("LICENSE", "NOTICE.md") if (ROOT / f).is_file()]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, f"{name}/{p.relative_to(src).as_posix()}")
        for p in legal:
            z.write(p, f"{name}/{p.name}")
    print(f"{out.relative_to(ROOT)}: {len(files) + len(legal)} archivos, {out.stat().st_size // 1024} KB")


def extras():
    """Modo sin CLI (aditivo): visor de un solo HTML y prompt para chats. No toca los .skill."""
    import subprocess
    for s in ("build_visor.py", "build_chat.py"):
        subprocess.run([sys.executable, str(ROOT / "skills" / "motion-studio" / "scripts" / s)], check=True)
    # GitHub Pages (carpeta docs/): el visor se abre desde una URL y el prompt de chat se puede leer por URL
    import shutil
    (ROOT / "docs" / ".nojekyll").touch()
    shutil.copy(ROOT / "dist" / "motion-studio-visor.html", ROOT / "docs" / "index.html")
    shutil.copy(ROOT / "dist" / "motion-studio-chat.md", ROOT / "docs" / "motion-studio-chat.md")


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
    for n in names:
        build(n)
    if not sys.argv[1:] or "motion-studio" in names:
        extras()
