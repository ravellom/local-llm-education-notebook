# Does a more lenient grading prompt help? It depends on the model

*[Versión en español](README.es.md)*

*December 2026 · Preliminary and indicative*

A by-product of the [short-answer grading extension](../2026-12_short-answer-grading-extension/README.md), using the same sample and results.

## Question

If the grading prompt is changed to accept correct answers worded differently, do models stop rejecting them? And what do they lose in exchange?

## What was done

- The same 200 answers from SciEntsBank, graded with two prompts. Prompt v1 asks for an answer that is correct and complete with respect to the reference. Prompt v2 asks only for the key idea of the reference, accepts rewording, and treats a partial answer that lacks the key idea as incorrect. The literal texts are in `materials/v1.0/scripts/2_corregir.py` of the previous run.
- Four models that were run with both prompts. Nothing was re-run for this note.
- The figures are reproduced with `materials/scripts/analisis_efecto_prompt.py` of the previous run.

## Result

| Model | Prompt | Accuracy [95% CI] | Detects correct | Detects incorrect | Kappa | Partial answers accepted (of 43) | Malformed outputs | Follows the wrong reference |
|---|---|---|---|---|---|---|---|---|
| Gemma 4 E4B | v1 | 0.780 [0.720–0.835] | 0.593 | 0.921 | 0.534 | 7 | 0 | 57 of 60 |
| Gemma 4 E4B | v2 | 0.785 [0.730–0.840] | 0.814 | 0.763 | 0.568 | 22 | 0 | 89 of 97 |
| Qwen3.5 9B | v1 | 0.815 [0.760–0.865] | 0.616 | 0.965 | 0.606 | 3 | 0 | 56 of 57 |
| Qwen3.5 9B | v2 | 0.810 [0.755–0.860] | 0.651 | 0.930 | 0.600 | 8 | 0 | 64 of 64 |
| Gemma 4 12B (laptop) | v1 | 0.855 [0.805–0.905] | 0.849 | 0.860 | 0.705 | 14 | 0 | 88 of 89 |
| Gemma 4 12B (laptop) | v2 | 0.780 [0.725–0.835] | 0.917 | 0.745 | 0.603 | 22 | 10 | 103 of 104 |
| Gemini 4 Carbon (agent) | v1 | 0.760 [0.700–0.815] | 0.488 | 0.965 | 0.481 | 4 | 0 | 46 of 46 |
| Gemini 4 Carbon (agent) | v2 | 0.815 [0.760–0.865] | 0.616 | 0.965 | 0.606 | 4 | 0 | 57 of 57 |

Paired comparison of v2 against v1, exact McNemar test, not planned in advance: Gemma E4B p = 1.000, Qwen p = 1.000, Gemma 12B p = 0.004 (worse with v2), Gemini p = 0.003 (better with v2).

Reading
- The effect depends on the model. Gemini improves clearly, Gemma 12B gets worse, and Gemma E4B and Qwen end up with the same accuracy as before.
- In Gemma E4B the same accuracy hides a trade. It detects far more correct answers (0.59 to 0.81) but lets through many more incorrect ones (specificity 0.92 to 0.76), and it accepts 22 of the 43 partial answers instead of 7.
- With v2, Gemma E4B stops following the reference in some cases. When given the reference of an unrelated question, 8 of the 97 answers it had judged correct stayed correct. The other models kept following the reference, with at most 1 exception (Gemma 12B, 1 of 104).
- Gemma 12B produced 10 malformed outputs with v2, with a verdict outside the two allowed values. They are counted as errors, which explains part of its drop. The rest of the drop comes from letting through more incorrect answers.

## What it means in the classroom

A prompt that "accepts rewording" is not a safe fix for a grader that is too strict. In one model it helped, in another it did nothing visible, and in a third it made things worse or made the grader lean less on the teacher's reference. Before using a grading prompt with a class, try it on a few dozen answers you have already graded yourself, and check both what it lets through and what it rejects.

## Caveats

- A single run per model and prompt.
- Comparisons not planned in advance.
- A single corpus, public since 2013, and only one subject area.
- Gemini was run through an agent, which adds its own instructions and does not allow fixing temperature or version.
- A verdict outside the two allowed values counts as an error. Another convention would change the Gemma 12B figures with v2.

## Files

No new data. The analysis script is `materials/scripts/analisis_efecto_prompt.py` in the [previous run](../2026-12_short-answer-grading-extension/materials/scripts/analisis_efecto_prompt.py).
