# Local LLM education notebook

*[Versión en español](README.es.md)*

An open notebook of preliminary runs testing AI models that run on local hardware, and comparing them with commercial models, on teaching tasks. Each folder in `runs/` is one concrete test, with its configuration, results and comments.

**Status of the contents.** Everything here is preliminary and indicative. These are small tests, mostly a single run, with comparisons that were not planned in advance. They help orient and generate hypotheses, not draw firm conclusions. Final tests, with a prior design, are published in papers and conference contributions, not here.

**No DOIs, on purpose.** This repository does not mint DOIs and is not connected to Zenodo. Work that has a DOI is listed in [`published/`](published/INDEX.md), with a link to its record.

## Runs

| Date | Run | Question | Summary |
|---|---|---|---|
| 2026-12 | [Short-answer grading, extension](runs/2026-12_short-answer-grading-extension/README.md) | Do commercial graders also follow the teacher's reference answer? | Every grader tested, local or commercial, follows the reference. A 12B model on a laptop matches Claude Opus 5.5 on this task. |
| 2026-12 | [Does a more lenient grading prompt help?](runs/2026-12_prompt-effect-short-answer-grading/README.md) | If the prompt accepts rewording, do graders stop rejecting correct answers? | It depends on the model. It helped Gemini, hurt Gemma 12B and changed little in Qwen. In Gemma E4B it traded fewer rejected correct answers for more accepted incorrect ones. |

## Layout

- `runs/` one folder per test, with `README.md` (result and comments) and `config_sheet.md` (full configuration).
- `template/` template for opening a new run.
- `protocols/` protocols fixed before running final tests. Each protocol is pinned by a dated commit.
- `published/` index of work with a DOI.

Each text has a Spanish version next to it (`.es.md`).

## How to read it

Results depend on the model, its version and quantization, the hardware and the prompt. They are not general comparisons between models. For teaching use, read them as a hint about what is worth trying, always with human review.

## License

Texts and figures, CC BY 4.0. Code, MIT. (To be confirmed.)
