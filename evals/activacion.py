#!/usr/bin/env python3
"""Corre la batería de docs/eval-activacion.md: un `claude -p` limpio por prompt, solo con la herramienta Skill, y anota qué skill pidió primero.

    python3 evals/activacion.py [--pasadas 1] [--jobs 3] [--out evals/activacion-AAAA-MM-DD.json]

Aísla lo medible: directorio vacío, sin CLAUDE.md (CLAUDE_CODE_DISABLE_CLAUDE_MDS=1), una sola herramienta (Skill), un turno.
Usa los plugins y skills instalados en el usuario: mide el description contra la competencia real. Cada prompt cuesta una sesión de modelo."""
import argparse, concurrent.futures as cf, json, os, pathlib, re, subprocess, tempfile, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = []
for ln in (ROOT / "docs/eval-activacion.md").read_text().splitlines():
    m = re.match(r"\|\s*([PDA]\d+)\s*\|\s*(.+?)\s*\|", ln)
    if m:
        rows.append((m.group(1), m.group(2)))


def run(pid, prompt):
    env = dict(os.environ, CLAUDE_CODE_DISABLE_CLAUDE_MDS="1")
    with tempfile.TemporaryDirectory() as d:
        p = subprocess.run(["claude", "-p", prompt, "--tools", "Skill", "--output-format", "stream-json", "--verbose", "--max-turns", "1",
                            "--strict-mcp-config", "--no-session-persistence"], cwd=d, env=env, capture_output=True, text=True, timeout=240)
    skill, said = None, ""
    for ln in p.stdout.splitlines():
        try:
            e = json.loads(ln)
        except Exception:
            continue
        if e.get("type") == "assistant":
            for c in e["message"].get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill" and skill is None:
                    skill = c["input"].get("skill")
                if c.get("type") == "text":
                    said += c["text"]
    return {"id": pid, "prompt": prompt, "skill": skill, "texto": said[:160]}


ap = argparse.ArgumentParser()
ap.add_argument("--pasadas", type=int, default=1)
ap.add_argument("--jobs", type=int, default=3)
ap.add_argument("--out", default=str(ROOT / f"evals/activacion-{datetime.date.today()}.json"))
a = ap.parse_args()
jobs = [(i, p) for _ in range(a.pasadas) for i, p in rows]
with cf.ThreadPoolExecutor(a.jobs) as ex:
    res = list(ex.map(lambda t: run(*t), jobs))
pathlib.Path(a.out).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
for r in res:
    print(f"{r['id']:4} {str(r['skill']):34} {r['prompt'][:70]}")
