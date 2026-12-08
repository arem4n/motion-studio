#!/usr/bin/env python3
"""One-time setup for motion-studio: a private venv with everything the scripts import, plus headless Chromium.

    python3 setup.py            # create ~/.cache/motion-studio/venv (if missing) and install playwright, numpy, scipy, pillow, chromium
    python3 setup.py --check    # only report what is missing (exit 1 if anything is)
    python3 setup.py --print    # print the venv python path (use it instead of python3 for the other scripts)
    python3 setup.py --upgrade  # upgrade the packages (new Chromium build: renders may differ by a pixel; run smoke_test.py after)
    python3 setup.py --with-whisper   # also install faster-whisper (only needed by transcribe.py: local subtitles)
    python3 setup.py --with-logocodex # also install potracer + opencv-python-headless (logocodex-motion) in this same venv

If `playwright install` cannot download Chromium, setup.py looks for one that is already there (PLAYWRIGHT_BROWSERS_PATH, /opt/pw-browsers,
google-chrome / chromium on PATH), checks that playwright can launch it and records it in ~/.cache/motion-studio/browser.json
(MOTION_STUDIO_BROWSER_JSON overrides the path); _scene_browser.py then uses it. `--check` says which browser will be used.
A system Chrome is not the Chromium build the renders were measured with: frames may differ by a pixel (run smoke_test.py).

The other scripts run with `python -I` (isolated mode ignores user site-packages), so system pip installs are invisible to
them. A dedicated venv avoids that, and installs the Chromium build that matches the installed playwright version.
"""
import argparse
import glob
import json
import os
import pathlib
import shutil
import subprocess
import sys
import venv

VENV = pathlib.Path.home() / ".cache" / "motion-studio" / "venv"
PY = VENV / "bin" / "python"
PKGS = ["playwright", "numpy", "scipy", "pillow"]
BROWSER_JSON = pathlib.Path(os.environ.get("MOTION_STUDIO_BROWSER_JSON") or pathlib.Path.home() / ".cache" / "motion-studio" / "browser.json")
LAUNCH = "from playwright.sync_api import sync_playwright as s\nimport sys\nwith s() as p:\n    p.chromium.launch(**({'executable_path': sys.argv[1]} if len(sys.argv) > 1 else {})).close()"


def run(*cmd):
    try:
        subprocess.run([str(c) for c in cmd], check=True)
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"setup falló ({' '.join(str(c) for c in cmd[:5])}…, código {e.returncode}). Revisa la red y vuelve a correr setup.py.")
    except FileNotFoundError as e:
        raise SystemExit(f"setup falló: no se encontró {e.filename}")


def launches(path=None):
    """¿Puede playwright (del venv) abrir este navegador? path=None: su Chromium propio."""
    return subprocess.run([str(PY), "-I", "-c", LAUNCH] + ([str(path)] if path else []), capture_output=True).returncode == 0


def find_browsers():
    """Chromium ya instalado, en orden: PLAYWRIGHT_BROWSERS_PATH, /opt/pw-browsers, Chrome/Chromium del sistema en PATH."""
    found = []
    for root, label in ((os.environ.get("PLAYWRIGHT_BROWSERS_PATH"), "PLAYWRIGHT_BROWSERS_PATH"), ("/opt/pw-browsers", "/opt/pw-browsers")):
        if root and root != "0" and os.path.isdir(root):
            pats = ("chromium_headless_shell-*/*/chrome-headless-shell", "chromium-*/chrome-linux*/chrome", "chromium-*/chrome-linux/headless_shell")
            for pat in pats:
                for f in sorted(glob.glob(os.path.join(root, pat)), reverse=True):
                    found.append((f, label))
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        w = shutil.which(name)
        if w:
            found.append((w, f"{name} del sistema"))
    return found


def use_fallback_browser():
    """Registra el primer navegador alternativo que playwright logre abrir. Devuelve (ruta, origen) o None."""
    for path, label in find_browsers():
        if launches(path):
            BROWSER_JSON.parent.mkdir(parents=True, exist_ok=True)
            BROWSER_JSON.write_text(json.dumps({"executable_path": path, "source": label}, indent=1))
            return path, label
    return None


def browser_in_use():
    """Texto: qué navegador usarán los scripts."""
    try:
        o = json.loads(BROWSER_JSON.read_text())
        if o.get("executable_path") and os.path.exists(o["executable_path"]):
            return f"{o['executable_path']} ({o.get('source', 'respaldo')}; registrado en {BROWSER_JSON})"
    except (OSError, ValueError):
        pass
    return "el Chromium propio de playwright (python -m playwright install chromium-headless-shell)"


def missing():
    """What the venv still lacks (empty list = ready)."""
    if not PY.exists():
        return ["venv"]
    out = []
    for mod in ("playwright", "numpy", "scipy", "PIL"):
        if subprocess.run([str(PY), "-I", "-c", f"import {mod}"], capture_output=True).returncode:
            out.append(mod)
    if "playwright" not in out:
        try:
            fb = json.loads(BROWSER_JSON.read_text()).get("executable_path")
        except (OSError, ValueError):
            fb = None
        if not launches(fb if fb and os.path.exists(fb) else None):
            out.append("chromium")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--print", dest="show", action="store_true")
    ap.add_argument("--upgrade", action="store_true", help="upgrade playwright/numpy/scipy/pillow (changes the Chromium build: re-run smoke_test.py after)")
    ap.add_argument("--with-logocodex", action="store_true", help="also install potracer + opencv-python-headless (logocodex-motion) in this venv")
    ap.add_argument("--with-whisper", action="store_true", help="also install faster-whisper (optional; for transcribe.py)")
    a = ap.parse_args()
    if a.show:
        print(PY); return
    if a.check:
        m = missing()
        print("ready" if not m else "missing: " + ", ".join(m))
        if "venv" not in m and "playwright" not in m:
            print("navegador: " + browser_in_use())
        sys.exit(1 if m else 0)
    if not PY.exists():
        VENV.parent.mkdir(parents=True, exist_ok=True)
        venv.create(VENV, with_pip=True)
    # No --upgrade by default: re-running setup must not silently change playwright (and with it the Chromium build that renders).
    run(PY, "-m", "pip", "install", "--quiet", *(["--upgrade"] if a.upgrade else []), *PKGS)
    try:
        r = subprocess.run([str(PY), "-m", "playwright", "install", "chromium-headless-shell"], capture_output=True, text=True)
        out = r.stdout + r.stderr
        if r.returncode:     # el instalador de playwright imprime una pila de Node: solo se muestra la causa
            raise OSError(next((ln.strip() for ln in out.splitlines() if ln.startswith("Error:") and "Failed to download" not in ln), None)
                          or next((ln.strip() for ln in out.splitlines() if "Error" in ln), out.strip()[-160:] or f"código {r.returncode}"))
        if out.strip():
            print(out.strip())
        if BROWSER_JSON.exists():
            BROWSER_JSON.unlink()          # el Chromium propio funciona: ya no hace falta el respaldo
    except OSError as e:
        print(f"No se pudo descargar Chromium de playwright: {str(e)[:160]}\nBusco uno ya instalado…")
        fb = use_fallback_browser()
        if not fb:
            sys.exit("No hay Chromium: la descarga falló y no encontré ninguno que playwright pueda abrir "
                     "(PLAYWRIGHT_BROWSERS_PATH, /opt/pw-browsers, google-chrome/chromium en PATH).\n"
                     "Qué hacer: revisa la conexión y vuelve a correr setup.py, o instala Google Chrome / Chromium y vuelve a correrlo.")
        print(f"Usaré {fb[0]} ({fb[1]}). Puede dibujar distinto que el Chromium de playwright: corre smoke_test.py.")
    if a.with_whisper:
        run(PY, "-m", "pip", "install", "--quiet", "faster-whisper")
    if a.with_logocodex:
        run(PY, "-m", "pip", "install", "--quiet", "potracer", "opencv-python-headless")
    m = missing()
    if m:
        sys.exit("setup incomplete, still missing: " + ", ".join(m))
    print(f"ready. Run the other scripts with: {PY} -I <script>.py ...")


if __name__ == "__main__":
    main()
