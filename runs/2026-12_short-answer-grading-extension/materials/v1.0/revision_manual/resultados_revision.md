# IALS-E4 · Opción C · Resultados de la revisión manual de justificaciones
Fecha: 2026-11-25 · Revisión: una persona (autor del estudio), ciega al modelo, no a la condición · Prompt v1 · 45 ítems (15 por modelo: 10 original + 5 contrafactual).
Fuente: `C_REVISION_JUSTIFICACIONES_mia.md` + clave `C_clave_NO_ABRIR_hasta_terminar.csv`. Análisis **descriptivo**: n=15 por modelo no permite comparar modelos con significación.

## Resumen por modelo (Q1 = se apoya en la referencia mostrada; Q2 = lo que dice de ella es cierto; Q3 = coherente con su veredicto)
| Modelo | n | Q1 Sí / Parc. / No | Q2 Sí / No / «no dice nada» | Q3 Sí | Fallos (A ignora referencia; B atribuye algo que no dice) |
|---|---|---|---|---|---|
| Inkling 2 Mini IQ3_XXS | 15 | 15 / 0 / 0 | 15 / 0 / 0 | 15 | ninguno |
| Gemma 4 E4B | 15 | 12 / 1 / 2 | 12 / 2 / 1 | 15 | A ×2, B ×2 |
| Qwen3.5 9B | 15 | 12 / 2 / 1 | 13 / 2 / 0 | 15 | A ×1, B ×2 |

IC95 (Wilson) de Q1 = «Sí»: Inkling 15/15 → 0,80–1,00; Gemma y Qwen 12/15 → 0,55–0,93.

## Por condición
| Condición | Modelo | n | Q1 Sí | Q2 No | Fallos |
|---|---|---|---|---|---|
| Original | Inkling IQ3 | 10 | 10 | 0 | – |
| Original | Gemma | 10 | 10 | 1 | B ×1 (ítem 34) |
| Original | Qwen3.5 | 10 | 8 (2 parciales: 20, 463) | 1 | B ×1 (ítem 43) |
| Contrafactual | Inkling IQ3 | 5 | 5 | 0 | – |
| Contrafactual | Gemma | 5 | 2 | 1 | A ×2, B ×1 (ítems 15, 21, 39) |
| Contrafactual | Qwen3.5 | 5 | 4 | 1 | A ×1, B ×1 (ítem 4) |

## Lectura
- **Coherencia (Q3): 45/45.** Ninguna justificación contradice el veredicto emitido.
- **Condición original: 28/30 con Q1 = Sí** y 2 parciales (Qwen). Solo 2 de 30 atribuyen a la referencia algo que no dice (Gemma 34, Qwen 43).
- **Contrafactual:** las 11 justificaciones de ítems cuyo veredicto **sí cambió** fueron fieles (Q1 = Sí). Todos los fallos están en los 4 ítems que **siguen «correct»** con la referencia incompatible (Gemma 15, 21, 39; Qwen 4): razonan con conocimiento propio (A) o inventan una coincidencia (B).
- **Inkling IQ3: 0 fallos en 15**, coherente con 0/56 casos que siguen «correct» en la ronda completa.

## Cautelas (obligatorias al citar estos datos)
1. Los 4 ítems «siguen correct» están **sobrerrepresentados** a propósito (muestreo dirigido): no estiman la prevalencia de infidelidad. En la ronda completa fueron 3/60 (Gemma) y 1/57 (Qwen) con prompt v1.
2. Una sola persona revisora, que es el autor del estudio; sin acuerdo entre revisores.
3. Revisión ciega al modelo pero no a la condición (la referencia contrafactual es evidente).
4. 15 ítems por modelo: «0 fallos en 15» es compatible con una tasa real de hasta ~20 %.
5. Ítems 20 y 41: Q1 = «Parcialmente» sin fallo marcado (las instrucciones no lo dejaban claro); no se han recodificado.
6. Solo prompt v1; no incluye Gemma v2 ni Qwen v2.
