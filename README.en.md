[English](README.en.md) | [Español](README.md)

# motion-studio

<video src="docs/demo/vitrina-web.mp4" autoplay muted loop playsinline width="280"></video>

*Showcase piece made with the skill itself (`kinetic` template, 9:16): `docs/demo/vitrina/timeline.js`. Validated with no FAIL or WARN (`docs/demo/hoja.png`).*

Two Claude skills that generate motion graphics as video, deterministically (every frame is a pure function of time: GSAP + Chromium + ffmpeg).

| Skill | What it is for |
|---|---|
| `skills/motion-studio` | General motion graphics: kinetic typography, data, explainers, 3D objects (Three.js), lower thirds, with sound (CC0 samples + synthesis) and automatic validation. |
| `skills/logocodex-motion` | Logo animation guided by LogocodeX semiotics (archetypes, typomorphy as a hidden guide). |

> The skill itself (`SKILL.md` and `references/`) is written in Spanish on purpose; its trigger description is bilingual, so it activates from English requests too. Only this repo surface is translated.

**Single source:** `skills/` is the only editable copy. The skill installed in Claude Code (`~/.claude/skills/motion-studio`) is a symlink to `skills/motion-studio`, so there is nothing to sync. `dist/` holds the packaged `.skill` files; regenerate them with `python3 build.py` after any change (the claude.ai copy is only updated by uploading `dist/motion-studio.skill` again).

`examples/hermes-sistema-agentes` is the `timeline.js` and `SPEC.md` of the 3D agent-system video (corrected 2026-10-28).

## Works in CLI and in chatbots

| Mode | Where | What you get | Test status |
|---|---|---|---|
| **CLI (full flow)** | Claude Code, Gemini CLI / Antigravity, Codex CLI | MP4 with sound, automatic validation and contact sheet | Tested in Claude Code, Codex and Antigravity (`docs/portabilidad.md`) |
| **Chatbot** | ChatGPT, Gemini web, claude.ai (no code execution) | The piece's `timeline.js`, which you watch and hear (synthetic preview) in the viewer; images come in through “Imágenes…”. **The MP4 is rendered afterwards** with `render.py` on a machine with Python | Tested with a simulated no-tools chat and with the CLIs run without tools; **in Gemini web the link does not open** (attach or paste the file); the rest of the path is untested in the real web interfaces |

How to start in each mode: *CLI* → “Quick start” below; *chatbot* → the next section.

## Quick start (motion-studio)
```bash
python3 skills/motion-studio/scripts/setup.py            # once: private venv + Chromium
PY=$(python3 skills/motion-studio/scripts/setup.py --print)   # use $PY instead of python3 below
$PY -I skills/motion-studio/scripts/new_project.py --project ./proj --format three --size 1080x1920 --personality premium --fonts bebas-neue:400,inter:500,700
$PY -I skills/motion-studio/scripts/validate.py --scene proj/scene.html --size 1080x1920 --sheet sheet.png
$PY -I skills/motion-studio/scripts/render.py --scene proj/scene.html --out video.mp4 --size 1080x1920
```
`render.py` picks how many browsers to run from the free RAM (≈0.9 GB per browser at 1080p, ≈2 GB at 4K, keeping 1.5 GB free).
Requirements: Python 3, Node/npm, ffmpeg. The rest (numpy, scipy, Pillow, playwright + Chromium) is installed by `setup.py`.

Validation (`validate.py`: 15 checks always run on a 2D scene; the rest are conditional — 3D, `MG.inFrame` marks, voice; the full catalogue is in the script's docstring): determinism lint, random access, hook, still ending, static stretch, safe area, size, contrast, overlapping texts, label cuts, text gaps, sound cues, continuity, fast movement and reading time; plus `entity_qa.py` (every element, frame by frame).

What each check measures, its threshold and what it does NOT guarantee: `skills/motion-studio/references/checks.md`.

After changing the kit, a template or the validator: `$PY -I skills/motion-studio/scripts/smoke_test.py` (`--matrix` for personalities and formats), then `python3 build.py`. If the kit, a template or the validator changes, re-render the showcase (`docs/demo/`) and re-run `validate.py` on it: the demo must never show anything the validator would flag as FAIL. If `assets/sfx/` or `make_sfx.py` changes: `$PY -I skills/motion-studio/scripts/audit_sfx.py`.

`docs/` keeps measurements and material that is **not** packaged into the `.skill` (data from this machine and from specific pieces).

`PIEZAS.md` is the evidence: what was published, with which project, and what the validator said about each piece. `docs/validacion-piezas-2026-11-30.md` is the first `validate.py` run against published material (0 FAIL on the 5 pieces of the series; 2 geometry FAILs in two blocks of cine-espejo).

## Using it from a chat (ChatGPT, Gemini, claude.ai)

The chat cannot run code: it writes the `timeline.js` and you watch it **in the browser, with nothing to install**, in the published viewer:

**▶ Viewer: <https://arem4n.github.io/motion-studio/>** (paste the chat's code and press Cargar; images via “Imágenes…”; includes a sound preview).

Starter message for the chat (copy and paste):

> Read https://arem4n.github.io/motion-studio/motion-studio-chat.md and use it as your instructions. I want: <your piece>.

Gemini web **could not open** the `raw.githubusercontent.com` link (tested 2026-12-26: “URL_FETCH_STATUS_NOT_IN_SEARCH_INDEX”); the GitHub Pages link above **has not been tested yet** in any chat. If your chat will not open it, **attach `motion-studio-chat.md` as a file** (it is in the [release](https://github.com/arem4n/motion-studio/releases/latest)) or paste its contents (26 KB) into the first message. The MP4 with sound only comes from `render.py` on a machine with Python.

## What runs where (photos and audio)

| Environment | Photos and audio |
|---|---|
| Claude Code, Gemini CLI / Antigravity (`install.py --target antigravity`), Codex CLI (`install.py --target codex`) | Everything: `measure_palette.py` on the photo, `MG.image`, real audio in the MP4 |
| claude.ai with skills | Upload `dist/motion-studio.skill` |
| Plain chat (ChatGPT, Gemini web, claude.ai without code): `dist/motion-studio-chat.md` + `dist/motion-studio-visor.html` | Photos: yes; in the viewer they are loaded with the “Imágenes…” button and the LLM refers to them by file name, never copying their bytes. Audio: designed with `MG.cue`; the viewer previews it with approximate synthetic timbres. **MP4: no**, it is rendered on a machine with Python. Voice-over, captions and music files: only with code execution (`references/agentes.md`) |

## Status and limits
- Sound: the measurable part is audited (`skills/motion-studio/scripts/audit_sfx.py`, report in `docs/audio-audit/`; 2026-12-26: 0 FAIL, after fixing clicks in `thud` and `tick` and the peak offset in `whoosh` and `sub`). **No person has listened to it yet**: the human review is in `docs/audio-audit/review.md`.
- Automatic activation: the `description` was rewritten with colloquial and English triggers, and the 30-prompt battery (`docs/eval-activacion.md`, `evals/activacion.py`) scored 18/18 on both passes of the current `description` and 0/6 on distractors (2026-12-26); photo + music and voice + caption requests also go to motion-studio. Only two passes: activation is not deterministic.
- There is no formal comparative evaluation (motion-studio vs. hand-written Remotion, with a blind rubric); the design is pending.
- It does not export to HyperFrames (see `skills/motion-studio/references/engine.md`).
- Remotion is optional (clips, voice with captions, several scenes): `references/router.md`, `remotion.md`, `subtitulos.md`. Its license depends on company size.
- Version history on GitHub: <https://github.com/arem4n/motion-studio> (public). The `motion-studio.skill` installer is downloaded from the release: <https://github.com/arem4n/motion-studio/releases>. `dist/` is not versioned; regenerate it with `python3 build.py`.
- MIT license for the kit code (see `LICENSE`). Pieces produced with it are not covered by that license: each has its own regime, and third-party logos belong to their owners.

See `NOTICE.md` for credits and third-party licenses.
