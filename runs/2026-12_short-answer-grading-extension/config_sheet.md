# Configuration sheet

## Data
- SciEntsBank (SemEval-2013 Task 7), `nkazi/SciEntsBank`, CC BY 4.0, test_ua split
- Stratified sample of 200 answers (86 correct, 114 incorrect), seed 42, five categories collapsed to two
- Counterfactual condition: reference from another question among the 10 lexically least similar (seed 43)

## Models
| Model | Version or digest | Quantization | Runtime | Hardware |
|---|---|---|---|---|
| Inkling 2 Mini | Unsloth GGUF | UD-IQ3_XXS and UD-Q8_K_XL | llama.cpp b12669 | Cluster, A100 80 GB |
| Inkling 2 Mini | digest 2b942cf76646 | IQ4_NL | Ollama 0.40.18 | Cluster, A100 80 GB |
| Gemma 4 E4B | (to complete) | (to complete) | (to complete) | Cluster |
| Qwen3.5 9B | (to complete) | (to complete) | (to complete) | Cluster |
| Gemma 4 12B | `gemma4:12b`, Ollama ID 6114515d63c1 (8.0 GB), 11.9B parameters | Q4_K_M | Ollama 0.40.21 (checked on 17 December, the runs were on 11 December) | Laptop (model to complete) |
| Gemini 4 Carbon | "Gemini 4 Carbon (Medium)" | n/a | Antigravity CLI | Commercial service |
| Claude Opus 5.5 | "Claude Opus 5.5 (Medium)" | n/a | Antigravity CLI | Commercial service |

## Parameters
- Local models through Ollama or llama.cpp. Gemma 12B with temperature 0, context 8192, 1500 max tokens. The model supports thinking and has it on by default in Ollama. In these runs it was not enabled, and none of the 800 outputs contains reasoning text (at most 74 output tokens).
- Commercial models, batches of 20 answers per condition, no temperature control. On the first 20 answers, the per-batch and answer-by-answer verdicts coincided 20 of 20 for Gemini.

## Prompt
Two versions, v1 and v2. Literal texts in the run materials.

## Metrics and analysis
Accuracy, macro F1, Cohen's kappa, sensitivity, specificity, 95% CI by bootstrap (2000 resamples, seed 1), exact McNemar for paired comparisons and Fisher for nominal ones. All comparisons are unplanned.

## Run date
December 2026.

## AI use statement
Analysis and writing assisted by Claude. Metrics are computed by a single script applied equally to all models. Final review by the author.
