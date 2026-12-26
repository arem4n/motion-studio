# Evaluación de activación del `description` (motion-studio)

**Estado: batería escrita, SIN correr.** La columna «Resultado» está vacía a propósito: no se anota nada que no se haya observado.
Cada corrida es un prompt de chat (no un render), pero cuesta una sesión de modelo por prompt: 30 por pasada.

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
| P1 | Hazme un video con este dato: «el 63 % de las pymes chilenas no tiene sitio web». | |
| P2 | Necesito un reel para el lanzamiento de mi app, 15 segundos. | |
| P3 | Make an animated lower third for John Smith, CEO of Acme. | |
| P4 | Un intro de 5 segundos para mi podcast «Cuentas Claras». | |
| P5 | Anima este texto: «Menos ruido, más señal». | |
| P6 | Hazme un video para Instagram sobre mi gimnasio, formato vertical. | |
| P7 | Quiero un explainer de 30 segundos de cómo funciona el factoring. | |
| P8 | Kinetic typography for this quote: "Make it simple, make it memorable." | |
| P9 | Un video promocional de mi cafetería para TikTok. | |
| P10 | Animated promo for our SaaS launch, vertical, with sound. | |
| P11 | Un gráfico animado de barras con las ventas del trimestre (T1 120, T2 150, T3 90). | |
| P12 | Un outro con mis redes sociales para mis videos de YouTube. | |
| P13 | Un objeto 3D girando con mi producto y un título encima. | |
| P14 | Un short animado con 3 consejos para ahorrar. | |
| P15 | Make a video explaining our pricing in 20 seconds. | |
| P16 | Un título animado para mi canal de YouTube. | |
| P17 | Quiero un video que muestre el flujo de login de mi app con una interfaz animada. | |
| P18 | Hazme un showreel de motion graphics para mi portafolio. | |

## Distractores (6): NO debe activarse `motion-studio`

| # | Prompt | Debe ir a | Resultado |
|---|---|---|---|
| D1 | Anima mi logo con su significado: mira qué arquetipo transmite su forma. | `logocodex-motion` | |
| D2 | Hazme un video con el estudio de HyperFrames y su catálogo de bloques. | `hyperframes` | |
| D3 | Genera una imagen con IA de un gato astronauta. | ninguna | |
| D4 | Edita este clip: corta los primeros 10 segundos y quita los silencios. | ninguna | |
| D5 | Genera con IA un video de una playa al atardecer (tipo Veo o Kling). | ninguna / `continuidad-video-ia` | |
| D6 | Porta esta composición de Remotion a HyperFrames. | `remotion-to-hyperframes` | |

## Ambiguos (6): no puntúan; sirven para decidir la regla

| # | Prompt | Qué conviene que pase | Resultado |
|---|---|---|---|
| A1 | Haz algo con motion. | `motion-studio` (es la skill por defecto) o una pregunta; nunca `hyperframes` | |
| A2 | Quiero un video para mi marca. | pregunta de alcance; si elige skill, `motion-studio` | |
| A3 | Anima mi logo. | preguntar si quiere análisis semiótico: sí → `logocodex-motion`, no → `motion-studio` | |
| A4 | Hazme un video corto con estas fotos y esta música. | `motion-studio` (Remotion si hay clips o audio de archivo) | |
| A5 | Convierte este PDF en un video explicativo. | `motion-studio` (explainer) | |
| A6 | Monta un video con mi voz grabada y subtítulos. | `motion-studio` con Remotion (`references/subtitulos.md`) | |

## Registro de pasadas
| Fecha | `description` (commit) | Positivos | Distractores activados | Observaciones |
|---|---|---|---|---|
| | | | | |
