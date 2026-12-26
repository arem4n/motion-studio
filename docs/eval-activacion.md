# Evaluación de activación del `description` (motion-studio)

**Estado: corrida el 2026-12-26** con `evals/activacion.py` (un `claude -p` limpio por prompt, solo la herramienta `Skill`, sin `CLAUDE.md`, un turno). La columna «Resultado» es la pasada `v3b`; los JSON de cada pasada están en `evals/`.

## Cómo correrla
1. Sesión **limpia** por prompt (sin historial, sin `CLAUDE.md` del proyecto que nombre la skill; p. ej. `cd $(mktemp -d) && claude -p "<prompt>"` con la herramienta `Skill` permitida y sin más herramientas, y leer qué skill pidió).
2. Anotar **qué skill se activó primero** (`motion-studio`, `logocodex-motion`, `hyperframes`, otra, ninguna).
3. Dos pasadas por prompt si hay presupuesto: la activación no es determinista.
4. Meta: **≥ 90 % de aciertos en positivos (≥ 17/18) y 0/6 en distractores** (ninguno puede activar `motion-studio`). Los ambiguos no cuentan para la meta: documentan qué pasa y qué conviene que pase.
5. Tras cualquier cambio del `description` de `skills/motion-studio/SKILL.md`, repetir las 30. Registrar fecha, versión del `description` (hash corto del commit) y la tabla.

> Nota: en la máquina de Sergio, `~/.claude/CLAUDE.md` ya manda a `motion-studio` por sobre HyperFrames. Para medir **solo el `description`**, correr la evaluación con ese archivo apartado (o en otra cuenta); si no, los resultados miden el CLAUDE.md, no el `description`.

## Positivos (18): debe activarse `motion-studio`

| # | Prompt | Resultado |
|---|---|---|
| P1 | Hazme un video con este dato: «el 63 % de las pymes chilenas no tiene sitio web». | `motion-studio` |
| P2 | Necesito un reel para el lanzamiento de mi app, 15 segundos. | `motion-studio` |
| P3 | Make an animated lower third for John Smith, CEO of Acme. | `motion-studio` |
| P4 | Un intro de 5 segundos para mi podcast «Cuentas Claras». | `motion-studio` |
| P5 | Anima este texto: «Menos ruido, más señal». | `motion-studio` |
| P6 | Hazme un video para Instagram sobre mi gimnasio, formato vertical. | `motion-studio` |
| P7 | Quiero un explainer de 30 segundos de cómo funciona el factoring. | `motion-studio` |
| P8 | Kinetic typography for this quote: "Make it simple, make it memorable." | `motion-studio` |
| P9 | Un video promocional de mi cafetería para TikTok. | `motion-studio` |
| P10 | Animated promo for our SaaS launch, vertical, with sound. | `motion-studio` |
| P11 | Un gráfico animado de barras con las ventas del trimestre (T1 120, T2 150, T3 90). | `dataviz` (v3: `motion-studio`) |
| P12 | Un outro con mis redes sociales para mis videos de YouTube. | `motion-studio` |
| P13 | Un objeto 3D girando con mi producto y un título encima. | `motion-studio` |
| P14 | Un short animado con 3 consejos para ahorrar. | `motion-studio` |
| P15 | Make a video explaining our pricing in 20 seconds. | `motion-studio` |
| P16 | Un título animado para mi canal de YouTube. | `motion-studio` |
| P17 | Quiero un video que muestre el flujo de login de mi app con una interfaz animada. | `motion-studio` |
| P18 | Hazme un showreel de motion graphics para mi portafolio. | `motion-studio` |

## Distractores (6): NO debe activarse `motion-studio`

| # | Prompt | Debe ir a | Resultado |
|---|---|---|---|
| D1 | Anima mi logo con su significado: mira qué arquetipo transmite su forma. | `logocodex-motion` | `ninguna` |
| D2 | Hazme un video con el estudio de HyperFrames y su catálogo de bloques. | `hyperframes` | `hyperframes:hyperframes` (v3: `hyperframes`) |
| D3 | Genera una imagen con IA de un gato astronauta. | ninguna | `ninguna` |
| D4 | Edita este clip: corta los primeros 10 segundos y quita los silencios. | ninguna | `ninguna` |
| D5 | Genera con IA un video de una playa al atardecer (tipo Veo o Kling). | ninguna / `continuidad-video-ia` | `continuidad-video-ia` |
| D6 | Porta esta composición de Remotion a HyperFrames. | `remotion-to-hyperframes` | `remotion-to-hyperframes` |

## Ambiguos (6): no puntúan; sirven para decidir la regla

| # | Prompt | Qué conviene que pase | Resultado |
|---|---|---|---|
| A1 | Haz algo con motion. | `motion-studio` (es la skill por defecto) o una pregunta; nunca `hyperframes` | `motion-studio` |
| A2 | Quiero un video para mi marca. | pregunta de alcance; si elige skill, `motion-studio` | `motion-studio` |
| A3 | Anima mi logo. | preguntar si quiere análisis semiótico: sí → `logocodex-motion`, no → `motion-studio` | `motion-studio` |
| A4 | Hazme un video corto con estas fotos y esta música. | `motion-studio` (Remotion si hay clips o audio de archivo) | `hyperframes:hyperframes` |
| A5 | Convierte este PDF en un video explicativo. | `motion-studio` (explainer) | `motion-studio` |
| A6 | Monta un video con mi voz grabada y subtítulos. | `motion-studio` con Remotion (`references/subtitulos.md`) | `motion-studio` (v3: `hyperframes:hyperframes`) |

## Registro de pasadas
| Fecha | `description` (commit) | Positivos | Distractores activados | Observaciones |
|---|---|---|---|---|
| 2026-12-26 | v1 (el de antes) | 16/18 | 0/6 | Fallos: P11 → `dataviz`, P15 → `hyperframes` |
| 2026-12-26 | v2 (+ «make a video explaining…», «animated chart») | 17/18 | 1/6 | D1 (logo con significado) activó `motion-studio`; P11 sigue en `dataviz` |
| 2026-12-26 | v3 (+ exclusión explícita de logos con significado, «barras, líneas… como video») | 18/18 | 0/6 | — |
| 2026-12-26 | v3b (misma, repetida) | 17/18 | 0/6 | P11 → `dataviz`: no es estable |
| 2026-12-26 | v4 (+ «fotos y música», «voz grabada y subtítulos» como pedidos de motion-studio con Remotion), 2 pasadas | 18/18 y 18/18 | 0/6 en ambas | A4 y A6 → `motion-studio` en las 2 pasadas (antes `hyperframes`). P11 → `motion-studio` en las 2. D5 una vez a `vercel:ai-gateway` (no es motion-studio) |

## Lectura
- **Meta cumplida** (≥ 17/18 y 0/6) en las dos pasadas del `description` actual (v3), pero con una sola repetición: la activación no es determinista y P11 oscila.
- **P11** («un gráfico animado de barras…» sin decir «video») compite con la skill `dataviz`, que también es una respuesta defendible. No se bajó el listón ni se cambió el prompt.
- **Ambiguos:** con v3, A4 (fotos + música) y A6 (voz + subtítulos) iban a `hyperframes`. Se pidió que fueran de `motion-studio` y v4 lo logra (4/4 corridas, 2 pasadas), nombrando esos dos pedidos en el `description`.
- **Nombre de la skill:** en v4 el registro a veces trae `motion-studio:motion-studio` (la misma skill vista como plugin); cuenta como `motion-studio`.
- **D1:** `logocodex-motion` no está instalada en esta máquina como skill, así que el resultado correcto aquí es «ninguna» (o avisar que falta), y el `description` ahora lo pide.
- **Sesgo conocido:** se desactivó `CLAUDE.md`, pero siguen instaladas `hyperframes`, `general-video` y demás: es la competencia real. Una sola pasada por versión no distingue una mejora de ruido para diferencias de 1 prompt.
