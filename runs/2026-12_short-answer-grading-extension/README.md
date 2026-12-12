# Short-answer grading, extension to commercial models and a local 12B model

*[Versión en español](README.es.md)*

*December 2026 · Preliminary and indicative*

Extends the [published report](https://doi.org/10.5281/zenodo.24557223) (in Spanish) with the same design, the same sample and the same prompt.

## Question

When a model grades a student's short answer, does it follow the reference answer written by the teacher, or ignore it and judge on its own? Do local and commercial models behave the same?

## What was done

- Sample of 200 answers from SciEntsBank (86 correct, 114 incorrect), graded as correct or incorrect.
- Two conditions. The original reference, and a reference from an unrelated question. If the model follows the reference, a correct answer should flip to incorrect under the wrong reference.
- Local models: Inkling 2 Mini with two different programs, Gemma 4 E4B, Qwen3.5 9B, and Gemma 4 12B on a laptop.
- Commercial models: Gemini 4 Carbon and Claude Opus 5.5, used through an agent, not through an API.
- Full configuration in [`config_sheet.md`](config_sheet.md).

## Result

Original prompt, 200 answers. Accuracy with 95% confidence interval.

| Model | Accuracy | Detects correct | Detects incorrect | Follows the wrong reference |
|---|---|---|---|---|
| Inkling 2 Mini (llama.cpp, IQ3) | 0.805 [0.750–0.855] | 0.605 | 0.956 | 56 of 57 |
| Inkling 2 Mini (llama.cpp, Q8) | 0.785 [0.730–0.840] | 0.558 | 0.956 | 52 of 53 |
| Inkling 2 Mini (Ollama) | 0.765 [0.705–0.820] | 0.512 | 0.956 | 49 of 49 |
| Gemma 4 E4B | 0.780 [0.720–0.835] | 0.593 | 0.921 | 57 of 60 |
| Qwen3.5 9B | 0.815 [0.760–0.865] | 0.616 | 0.965 | 56 of 57 |
| Gemma 4 12B (laptop) | 0.855 [0.805–0.905] | 0.849 | 0.860 | 88 of 89 |
| Gemini 4 Carbon (agent) | 0.760 [0.700–0.815] | 0.488 | 0.965 | 46 of 46 |
| Claude Opus 5.5 (agent) | 0.860 [0.810–0.905] | 0.814 | 0.895 | 82 of 82 |

Reading
- Every grader, local or commercial, follows the teacher's reference. None ignores it.
- Inkling, Gemma E4B, Qwen and Gemini are strict. They catch almost all incorrect answers and reject many correct ones that are worded differently.
- Gemma 4 12B, on a laptop and in about 4 seconds per answer, is at the level of Claude Opus 5.5 on this task.
- Changing the prompt to accept rewording helps Gemini and hurts Gemma 12B. The effect depends on the model.

## What it means in the classroom

For grading short answers against a rubric, a mid-size local model is a reasonable option, with the advantage that students' answers never leave the machine. Still, every model gets about one answer in seven or eight wrong, and the strict ones mostly penalize students who answer correctly in other words. Use it as a first pass with teacher review, not as a final grade.

## Caveats

- A single run per configuration.
- Comparisons not planned in advance, to be read as indicative.
- The commercial models were run through an agent, which adds its own instructions and does not allow fixing temperature or version.
- Claude Opus 5.5 is from the same family as the assistant that helped prepare the analysis. Metrics were computed with the same script for every model.
- SciEntsBank has been public since 2013 and may have been in the models' training data.
- With a real group of students, data protection rules would have to be met before sending answers to a commercial service.

## Files

Everything is in `materials/`. Its `LEEME.md` describes the contents (in Spanish).

- `materials/v1.0/` sample of 200 answers, original scripts and results of the cluster models (Inkling llama.cpp, Gemma E4B, Qwen), and the manual review.
- `materials/` results of this extension: Inkling on Ollama, Gemma 12B on the laptop, batches and answers of Gemini and Opus.
- `materials/scripts/` grader with support for OpenAI-compatible APIs, and analysis of the comparisons.

`analisis_comerciales.py` expects the folder structure of the original study and reads some compressed cluster files that are not included. To reproduce the figures in the tables, adjust the paths.
