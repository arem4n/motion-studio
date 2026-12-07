#!/usr/bin/env python3
"""Arma el visor de un solo archivo (modo sin CLI): dist/motion-studio-visor.html.

    python3 build_visor.py [--out ruta.html] [--no-three]

El visor trae el kit MG, GSAP y (opcional) Three.js dentro de un único HTML. Se abre con doble clic en cualquier navegador:
pegas el timeline.js que escribió un LLM (en un chat, sin ejecutar nada), lo ves moverse, avanzas cuadro a cuadro y lo guardas.
GSAP no se versiona (ver NOTICE.md): se baja de npm al armar el visor, igual que hace new_project.py. Necesita Node/npm solo para eso."""
import argparse, json, pathlib, shutil, subprocess, tempfile

SKILL = pathlib.Path(__file__).resolve().parent.parent
a = argparse.ArgumentParser()
a.add_argument("--out", default=str(SKILL.parent.parent / "dist" / "motion-studio-visor.html"))
a.add_argument("--no-three", action="store_true", help="sin Three.js (0,75 MB menos; las escenas MG.three no funcionarán)")
a = a.parse_args()

cache = pathlib.Path.home() / ".cache" / "motion-studio" / "npm"
cache.mkdir(parents=True, exist_ok=True)
gsap = cache / "node_modules" / "gsap" / "dist" / "gsap.min.js"
if not gsap.exists():
    (cache / "package.json").write_text('{"name":"ms-cache","private":true}')
    subprocess.run(["npm", "i", "gsap", "--silent", "--no-fund", "--no-audit"], cwd=cache, check=True)

tpl = (SKILL / "assets" / "visor" / "visor.template.html").read_text()
example = (SKILL / "assets" / "templates" / "blank" / "timeline.js").read_text()
parts = {
    "__GSAP__": gsap.read_text(),
    "__MG__": (SKILL / "assets" / "lib" / "mg.js").read_text(),
    "__THREE__": "" if a.no_three else (SKILL / "assets" / "vendor" / "three.min.js").read_text(),
    "__TOKENS__": (SKILL / "assets" / "personalities.json").read_text(),
    "__EXAMPLE__": json.dumps(example),
}
html = tpl
for k, v in parts.items():
    html = html.replace(k, v.replace("</script", "<\\/script") if k not in ("__TOKENS__", "__EXAMPLE__") else v)
out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html)
print(f"{out}: {out.stat().st_size // 1024} KB")
