# Evaluación comparativa: motion-studio vs. Remotion a mano

**Estado: diseño, SIN ejecutar.** Necesita horas de trabajo humano y tres personas que puntúen a ciegas; ninguna de las dos cosas se simula. Las tablas están vacías a propósito.
Cuando haya datos, la conclusión va a `skills/motion-studio/references/router.md` (en qué casos gana Remotion nativo).

## Qué se compara
Los mismos 5 encargos, hechos por (a) motion-studio (flujo completo, motor GSAP + `render.py`) y (b) Remotion escrito a mano, sin el kit.

| # | Encargo (de `PIEZAS.md`, versión de 15 s: recortar la pieza publicada a su primer tramo con guion y voz) | Proyecto de origen |
|---|---|---|
| 1 | Dimensiones | `metasergius-tiktok/p1-dimensiones-v2` |
| 2 | Intención | `metasergius-tiktok/p4-intencion` |
| 3 | Polaridad | `metasergius-tiktok/p2-polaridad` |
| 4 | Consciencia | `metasergius-tiktok/p3-conciencia` |
| 5 | Entre frecuencias | `metasergius-tiktok/p5-espectro` |

Se usan 15 s y no los 42–53 s publicados porque 10 piezas completas son semanas de trabajo; 15 s bastan para comparar jerarquía, ritmo y sonido.

## Reglas para que no sea una comparación amañada
1. **Mismo encargo escrito**, mismos textos y datos, misma voz y música de archivo (la voz y los subtítulos son terreno natural de Remotion: si solo hay piezas sin voz, Remotion pierde por diseño; incluir al menos 2 piezas con voz).
2. **Tope de tiempo igual** para ambas (p. ej. 4 h por pieza); si no llega a un MP4 aprobado, se anota «no llegó».
3. **Quien hace (b) debe dominar Remotion.** El autor del kit conoce mejor motion-studio: ese sesgo se declara y, si se puede, (b) lo hace otra persona.
4. **Orden y nombres aleatorizados** para quien puntúa; se quitan marcas de agua, créditos y nombres de archivo.
5. **Tres jurados** que no saben qué herramienta hizo cuál y no participaron en ninguna pieza. Puntúan cada pieza sin ver la otra versión de su encargo, y una vez más lado a lado.

## Qué se mide
| Métrica | Cómo | Límite que hay que declarar |
|---|---|---|
| Tiempo humano hasta MP4 aprobado | Cronómetro de trabajo activo (sin esperar renders) | Una sola persona por herramienta: no es una distribución |
| FAIL/WARN del validador | `validate.py` sobre (a). **No existe para (b)**: el validador lee `scene.html` del kit y no entiende una composición Remotion | No es comparable entre las dos. Para ambas sí valen las medidas sobre el MP4: fotogramas negros, loudness y true peak (`render.py` las imprime; con `ffmpeg` para (b)) |
| Rúbrica ciega, 1–5 en 6 criterios | Jerarquía, ritmo, legibilidad, carácter, sonido, originalidad; definición de cada nivel escrita antes de ver nada | Con 3 jurados y 5 piezas, una diferencia menor de ~0,5 puntos no es señal. Se reporta el rango, no solo la media |
| Tiempo de render | Reloj de pared, misma máquina | La máquina de Sergio (7 GB) condiciona los dos |

## Resultados
| Encargo | Herramienta | Horas hasta aprobar | FAIL/WARN | Negro/LUFS/true peak | Rúbrica (jerarquía · ritmo · legib. · carácter · sonido · original.) |
|---|---|---|---|---|---|
| 1 | motion-studio | | | | |
| 1 | Remotion a mano | | n/a | | |
| 2 | motion-studio | | | | |
| 2 | Remotion a mano | | n/a | | |
| 3 | motion-studio | | | | |
| 3 | Remotion a mano | | n/a | | |
| 4 | motion-studio | | | | |
| 4 | Remotion a mano | | n/a | | |
| 5 | motion-studio | | | | |
| 5 | Remotion a mano | | n/a | | |

## Qué ya se sabe (sin ejecutar esto)
Una pieza de 45 s (`erp-southsoft-v2`) tardó 54,0 s en Remotion contra 56,8 s con `render.py` usando las mismas escenas: la velocidad de render no es un criterio. Remotion se elige por función (clips, audio de archivo, voz con subtítulos, variantes desde datos), no por velocidad (`references/router.md`).
