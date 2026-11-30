# Validación de las piezas publicadas (30 nov 2026)

Primera vez que se corre `validate.py` sobre el material ya publicado. Hasta hoy
sólo se había usado en pruebas de humo.

## Método

```
validate.py --scene scene.html --size 1080x1920 --report <pieza>.json --sheet <pieza>.png
```

1080x1920, navegador headless, 30 fps por defecto. Una corrida por pieza.

- Las **5 piezas de `metasergius-tiktok`** tienen su `scene.html` y la duración
  medida por el validador coincide con la del MP4 publicado (dentro de 0,1 s):
  lo validado **es** la pieza publicada.
- Los **shorts de `cine-espejo`** no tienen `scene.html`: se arman con ffmpeg a
  partir de bloques de animación (`anim/s0X`) más material de películas y
  subtítulos `.ass`. Lo que se validó fueron los **bloques**, no el corte final.
  La correspondencia short↔bloque está inferida por tema, no documentada.

## Resultado por pieza

| pieza | duración validada | MP4 publicado | PASS | WARN | FAIL |
|---|---|---|---|---|---|
| `p1-dimensiones-v2` | 52,9 s | 52,918 s | 10 | 6 | 0 |
| `p2-polaridad` | 49,9 s | 49,922 s | 11 | 6 | 0 |
| `p3-conciencia` | 42,4 s | 42,422 s | 10 | 6 | 0 |
| `p4-intencion` | 48,2 s | 48,250 s | 9 | 7 | 0 |
| `p5-espectro` | 41,6 s | 41,610 s | 12 | 5 | 0 |
| `s01-24-cuadros` | 157,2 s | — | 12 | 3 | 1 |
| `s02-la-mirada` | 61,1 s | — | 12 | 2 | 1 |
| `s03-el-sonido` | 64,7 s | — | 12 | 3 | 0 |

**0 FAIL en las 5 piezas de tiktok. 2 FAIL en bloques de cine-espejo.**

## Detalle de lo que no pasó

### `p1-dimensiones-v2` — 52,9 s

- **WARN** `lint` — callbacks run as the playhead passes and break random access
- **WARN** `three-framing` — three.js is loaded but no 3D mesh was exposed in the settled frames: three-framing/three-size did NOT run (check the console for a MG.three error)
- **WARN** `text-size` — too small for a phone: [(51.9, 'Serie Percepción · 03/05', 30), (52.0, 'Serie Percepción · 03/05', 30), (52.1, 'Serie Percepción · 03/05', 30), (52.2, 'Serie Percepción · 03/05', 30)]
- **WARN** `text-gap` — 2.25s with no visible text (ending t=50.50s)
- **WARN** `continuity` — 0/1 boundaries carried (score 0.00); replaced at t=[48.2]
- **WARN** `read-time` — on screen shorter than it takes to read (t, text, shown s, needed s): [(1.4, 'habitamos un univers', 2.6, 4.3), (5.2, 'Pero ¿y si solo perc', 3.0, 4.2), (8.2, 'y lo interpretamos c', 2.0, 4.0), (10.6, 'Para entenderlo, par', 2.0, 3.8)] — fine if the voice says the same words

### `p2-polaridad` — 49,9 s

- **WARN** `lint` — callbacks run as the playhead passes and break random access
- **WARN** `three-framing` — three.js is loaded but no 3D mesh was exposed in the settled frames: three-framing/three-size did NOT run (check the console for a MG.three error)
- **WARN** `text-size` — too small for a phone: [(48.7, 'Serie Percepción · 04/05', 28), (48.8, 'Serie Percepción · 04/05', 28), (48.9, 'Serie Percepción · 04/05', 28), (49.0, 'Serie Percepción · 04/05', 28)]
- **WARN** `text-gap` — 2.00s with no visible text (ending t=47.50s)
- **WARN** `continuity` — 0/2 boundaries carried (score 0.00); replaced at t=[7.2, 45.2]
- **WARN** `read-time` — on screen shorter than it takes to read (t, text, shown s, needed s): [(7.8, 'Pero ¿y si esa separ', 1.8, 3.2), (9.4, 'solo existe en tu me', 1.8, 3.1), (11.8, 'Imagina un vacío, si', 2.0, 3.3), (15.6, 'de pronto hay un ade', 2.4, 4.0)] — fine if the voice says the same words

### `p3-conciencia` — 42,4 s

- **WARN** `lint` — callbacks run as the playhead passes and break random access
- **WARN** `three-framing` — three.js is loaded but no 3D mesh was exposed in the settled frames: three-framing/three-size did NOT run (check the console for a MG.three error)
- **WARN** `text-size` — too small for a phone: [(41.3, 'Serie Percepción · 02/05', 28), (41.4, 'Serie Percepción · 02/05', 28), (41.5, 'Serie Percepción · 02/05', 28), (41.6, 'Serie Percepción · 02/05', 28)]
- **WARN** `text-gap` — 1.75s with no visible text (ending t=39.50s)
- **WARN** `continuity` — 0/1 boundaries carried (score 0.00); replaced at t=[37.6]
- **WARN** `read-time` — on screen shorter than it takes to read (t, text, shown s, needed s): [(3.4, 'es la superposición ', 1.8, 3.4), (7.6, 'todo lo que recibist', 1.6, 3.9), (9.2, 'tu escuela y tu ento', 1.6, 3.1), (13.4, 'los estímulos que ca', 2.0, 4.0)] — fine if the voice says the same words

### `p4-intencion` — 48,2 s

- **WARN** `lint` — callbacks run as the playhead passes and break random access
- **WARN** `three-framing` — three.js is loaded but no 3D mesh was exposed in the settled frames: three-framing/three-size did NOT run (check the console for a MG.three error)
- **WARN** `text-size` — too small for a phone: [(47.1, 'Serie Percepción · 05/05', 28), (47.2, 'Serie Percepción · 05/05', 28), (47.3, 'Serie Percepción · 05/05', 28), (47.4, 'Serie Percepción · 05/05', 28)]
- **WARN** `text-gap` — 2.50s with no visible text (ending t=46.00s)
- **WARN** `continuity` — 0/1 boundaries carried (score 0.00); replaced at t=[43.6]
- **WARN** `fast-move` — fastest travel 84 px/frame at 30 fps (t=43.6s, '#52'); render with --shutter 8 or it strobes
- **WARN** `read-time` — on screen shorter than it takes to read (t, text, shown s, needed s): [(0.2, 'Todo lo que lees, ve', 2.6, 3.6), (2.6, 'llega a ti con una i', 2.4, 3.4), (5.4, 'El filósofo Roland B', 2.2, 4.0), (8.0, 'no existe el mensaje', 2.0, 3.5)] — fine if the voice says the same words

### `p5-espectro` — 41,6 s

- **WARN** `lint` — callbacks run as the playhead passes and break random access
- **WARN** `three-framing` — three.js is loaded but no 3D mesh was exposed in the settled frames: three-framing/three-size did NOT run (check the console for a MG.three error)
- **WARN** `text-size` — too small for a phone: [(37.3, 'PERCEPCIÓN · 01', 26), (40.3, 'SERIE PERCEPCIÓN · 01/05', 28), (40.4, 'SERIE PERCEPCIÓN · 01/05', 28), (40.7, 'SERIE PERCEPCIÓN · 01/05', 28)]
- **WARN** `continuity` — 0/2 boundaries carried (score 0.00); replaced at t=[24.8, 37.4]
- **WARN** `read-time` — on screen shorter than it takes to read (t, text, shown s, needed s): [(0.2, 'Crees que ves la rea', 1.6, 3.2), (2.2, 'Pero tus sentidos so', 2.2, 3.8), (5.0, 'Toda la luz que exis', 1.6, 3.0), (6.4, 'desde las ondas de r', 2.6, 4.6)] — fine if the voice says the same words

### `s01-24-cuadros` — 157,2 s

- **WARN** `lint` — callbacks run as the playhead passes and break random access
- **WARN** `static-stretch` — longest unchanged stretch 2.9s (ending t=155.6s)
- **FAIL** `safe-area` — outside margins (0.06,0.10,0.06,0.14): [(34.6, 'shape')]
- **WARN** `rhythm` — shot lengths 33.0-88.2s (2.7x): too even, vary them >= 4x (short hits next to long holds)

### `s02-la-mirada` — 61,1 s

- **WARN** `hook (first change)` — first visible change at t=0.7s
- **WARN** `static-stretch` — longest unchanged stretch 3.1s (ending t=45.5s)
- **FAIL** `safe-area` — outside margins (0.06,0.10,0.06,0.14): [(4.2, 'shape'), (7.0, 'shape'), (10.0, 'shape'), (14.2, 'shape'), (19.0, 'shape')]

### `s03-el-sonido` — 64,7 s

- **WARN** `hook (first change)` — first visible change at t=0.8s
- **WARN** `static-stretch` — longest unchanged stretch 2.7s (ending t=24.8s)
- **WARN** `continuity` — 0/1 boundaries carried (score 0.00); replaced at t=[59.6]

## Lo que esto significa

1. **Ninguna pieza publicada estaba verificada.** No existía un solo reporte.
2. Las 5 piezas de tipo "serie" están limpias de FAIL, pero comparten un patrón
   de WARN que vale la pena mirar en conjunto: el rótulo `Serie Percepción NN/05`
   a 28–30 px es pequeño para un teléfono, y hay textos que quedan en pantalla
   menos tiempo del que tardan en leerse.
3. La advertencia de `read-time` hay que leerla con cuidado: **sin `words.js`
   este chequeo estima**. La narración puede estar diciendo el texto mientras el
   rótulo "se lee" más lento. La prueba está en que, al cargar la voz de Austral
   con `transcribe.py --js`, dos textos que se suponían narrados resultaron no
   estar en la voz. Donde importa, medir con `words.js`.
4. `three-framing` no es un PASS silencioso: avisa que three.js está cargado pero
   ningún mesh quedó expuesto, o sea que el chequeo 3D **no se aplicó**. En estas
   piezas no hay 3D real, así que el aviso es correcto.
5. Los 2 FAIL de `safe-area` son geometría real fuera del margen (`shape`), no
   texto: en `s02-la-mirada` en cinco instantes distintos (t=4,2 a 19,0 s). Si
   esos bloques están dentro de los shorts publicados, el defecto se ve en
   pantalla.
