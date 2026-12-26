#!/usr/bin/env python3
"""Auditoría automática de las señales de sonido (la mitad medible; la otra mitad es escucharlas: docs/audio-audit/review.md).

    $PY -I scripts/audit_sfx.py [--mp4 docs/audio-audit/audit.mp4] [--timeline docs/audio-audit/timeline.js] [--out docs/audio-audit/report.json]

Mide la pieza docs/audio-audit (las 9 señales, una cada SPACING s, con el PICO en PEAK0 + i*SPACING: el kit coloca cada cue para que
su pico caiga en t). Los tiempos se leen del propio timeline.js, así que no hay una segunda lista que se desfase.
Las medidas de forma (bordes, duración, dónde cae el pico) salen de la pista que arma make_sfx.py ANTES del códec: el AAC del MP4
suaviza los bordes y escondería los clics. El MP4 (si existe) aporta lo que se entrega: pico tras el master y suelo de ruido.
Por señal: pico, RMS, duración efectiva (> -40 dBFS), muestras recortadas, bordes duros (la señal arranca o termina con un salto:
clic), desfase del pico respecto a t. Sale con código 1 si hay un FAIL.

Qué NO mide: si el timbre suena bien, si «hit» parece un impacto y no un látigo, si enmascara voz o música. Eso es humano.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import wave

try:
    import numpy as np
except ImportError:
    raise SystemExit("falta numpy en este intérprete (-I oculta los paquetes de usuario): usa el python que imprime setup.py --print")

ROOT = pathlib.Path(__file__).resolve().parents[3]
SR = 44100
PRE, POST = 1.0, 1.2        # ventana de análisis alrededor del pico (whoosh/riser llegan antes; sub/shimmer se alargan después)
GAP = 0.15                  # margen de silencio a cada lado de la ventana para medir el suelo de ruido
# duración efectiva esperada por tipo (s). Fuera de rango = WARN: la intención manda, no el número.
DUR = {"tick": (0.01, 0.30), "step": (0.03, 0.80), "pop": (0.03, 0.90), "thud": (0.10, 1.40), "hit": (0.20, 2.50),
       "shimmer": (0.40, 4.00), "whoosh": (0.20, 1.50), "riser": (0.30, 1.60), "sub": (0.25, 2.50)}


def read_plan(tl):
    src = pathlib.Path(tl).read_text()
    cues = re.search(r"var CUES\s*=\s*\[(.*?)\]", src, re.S)
    p0 = re.search(r"PEAK0\s*=\s*([\d.]+)", src)
    sp = re.search(r"SPACING\s*=\s*([\d.]+)", src)
    if not (cues and p0 and sp):
        raise SystemExit(f"{tl}: no encuentro CUES / PEAK0 / SPACING")
    rd = re.search(r"RISER_DUR\s*=\s*([\d.]+)", src)
    names = re.findall(r"'([a-z]+)'", cues.group(1))
    return names, float(p0.group(1)), float(sp.group(1)), float(rd.group(1)) if rd else None


def read_wav(path):
    with wave.open(str(path)) as w:
        raw, ch = w.readframes(w.getnframes()), w.getnchannels()
    y = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    return y.reshape(-1, ch).mean(axis=1) if ch > 1 else y


def load_mp4(mp4):
    with tempfile.TemporaryDirectory() as d:
        wav = pathlib.Path(d) / "a.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vn", "-ac", "1", "-ar", str(SR), "-acodec", "pcm_s16le", str(wav)], check=True)
        return read_wav(wav)


def load_raw(names, p0, sp, duration, riser_dur):
    """La pista de make_sfx.py (la misma que render.py mezcla) para esas señales, sin códec ni master."""
    cues = [{"name": n, "t": p0 + i * sp, **({"dur": riser_dur} if n == "riser" and riser_dur else {})} for i, n in enumerate(names)]
    with tempfile.TemporaryDirectory() as d:
        c, w = pathlib.Path(d) / "cues.json", pathlib.Path(d) / "raw.wav"
        c.write_text(json.dumps(cues))
        subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).parent / "make_sfx.py"), "--cues", str(c), "--duration", f"{duration:.3f}", "--out", str(w)],
                       check=True, stdout=subprocess.DEVNULL)
        return read_wav(w)


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def edge_level(seg, idx):
    """Nivel (dBFS) de la muestra donde la señal cruza -60 dBFS. Una señal que nace o muere suave cruza justo ahí (~ -60);
    una cortada en seco salta de silencio a un valor alto, y ese salto es el clic."""
    return db(abs(seg[idx]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mp4", default=str(ROOT / "docs/audio-audit/audit.mp4"))
    ap.add_argument("--timeline", default=str(ROOT / "docs/audio-audit/timeline.js"))
    ap.add_argument("--out", default=str(ROOT / "docs/audio-audit/report.json"))
    a = ap.parse_args()
    names, p0, sp, riser_dur = read_plan(a.timeline)
    total = p0 + (len(names) - 1) * sp + POST + 0.6
    y = load_raw(names, p0, sp, total, riser_dur)
    mp4 = load_mp4(a.mp4) if pathlib.Path(a.mp4).is_file() else None
    report, fails, warns = {}, [], []
    for i, name in enumerate(names):
        t = p0 + i * sp
        lo, hi = max(0, int((t - PRE) * SR)), min(len(y), int((t + POST) * SR))
        seg = y[lo:hi]
        env = np.abs(seg)
        peak, rms = db(env.max()), db(np.sqrt((seg ** 2).mean()))
        above = np.nonzero(env > 10 ** (-40 / 20))[0]
        dur = (above[-1] - above[0]) / SR if len(above) else 0.0           # de la primera a la última muestra audible
        clipped = int((env >= 0.999).sum())
        thr = np.nonzero(env > 10 ** (-60 / 20))[0]
        if len(thr):
            start_db, end_db = edge_level(seg, thr[0]), edge_level(seg, thr[-1])
            at = (lo + thr[0]) / SR - t                                    # cuándo empieza la señal respecto al pico (<= 0)
            pk_at = (lo + int(env.argmax())) / SR - t
        else:
            start_db = end_db = -120.0; at = pk_at = 0.0
        floor, master = None, None
        if mp4 is not None:
            m = mp4[lo:hi]
            master = db(np.abs(m).max()) if len(m) else -120.0
            gap = np.concatenate([mp4[max(0, lo - int(GAP * SR)):lo], mp4[hi:hi + int(GAP * SR)]])
            floor = db(np.abs(gap).max()) if len(gap) else -120.0
        e = {"peak_dBFS": round(peak, 1), "rms_dBFS": round(rms, 1), "dur_s": round(dur, 2), "clipped_samples": clipped,
             "start_edge_dBFS": round(start_db, 1), "end_edge_dBFS": round(end_db, 1),
             "peak_offset_s": round(pk_at, 3)}
        if mp4 is not None:
            e["master_peak_dBFS"], e["gap_floor_dBFS"] = round(master, 1), round(floor, 1)
        report[name] = e
        if peak < -60:
            fails.append(f"{name}: señal ausente (pico {e['peak_dBFS']} dBFS)")
            continue
        if clipped:
            fails.append(f"{name}: {clipped} muestras recortadas")
        if master is not None and master > -1.5:
            fails.append(f"{name}: pico entregado {e['master_peak_dBFS']} dBFS (techo -1,5)")
        if start_db > -40:
            fails.append(f"{name}: arranque en seco ({e['start_edge_dBFS']} dBFS al cruzar -60): clic de inicio")
        if end_db > -40:
            fails.append(f"{name}: corte en seco al final ({e['end_edge_dBFS']} dBFS): clic de cola")
        if abs(pk_at) > 0.040:
            warns.append(f"{name}: el pico cae {pk_at * 1000:+.0f} ms respecto a t (el golpe visual y el sonido no coinciden)")
        lo_d, hi_d = DUR.get(name, (0, 99))
        if not lo_d <= dur <= hi_d:
            warns.append(f"{name}: duración efectiva {dur:.2f} s fuera de lo esperable ({lo_d}-{hi_d} s)")
        if floor is not None and floor > -50:
            warns.append(f"{name}: el hueco vecino no es silencio ({e['gap_floor_dBFS']} dBFS; un silencio es < -60 salvo la cola de la señal anterior)")
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.out).write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n")
    print(f"{'señal':8} {'pico':>7} {'rms':>7} {'dur':>6} {'ini':>7} {'fin':>7} {'Δpico':>8} {'master':>7}")
    for n, e in report.items():
        print(f"{n:8} {e['peak_dBFS']:7.1f} {e['rms_dBFS']:7.1f} {e['dur_s']:5.2f}s {e['start_edge_dBFS']:7.1f} {e['end_edge_dBFS']:7.1f} {e['peak_offset_s'] * 1000:+6.0f}ms {e.get('master_peak_dBFS', float('nan')):7.1f}")
    for w in warns:
        print("WARN", w)
    for f in fails:
        print("FAIL", f)
    print(f"\n{len(names)} señales: {len(fails)} FAIL, {len(warns)} WARN -> {a.out}")
    print("Falta la escucha humana: docs/audio-audit/review.md")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
