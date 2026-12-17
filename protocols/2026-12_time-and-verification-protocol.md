# Protocol: more drafts per answer and agreement as a check, with a small local grader

*[Versión en español](2026-12_time-and-verification-protocol.es.md)*

**Status.** Fixed by the commit that adds this file. Anything changed after that commit must be added as a dated amendment, not by editing this text. Nothing has been run for this protocol.

## Question

Can a small local model, given more time per answer, grade short answers against a teacher's reference more reliably? "More time" means several independent drafts per answer. Agreement among drafts is used as a cheap automatic check, to flag answers that should go to the teacher.

## Hypotheses

- H1. Majority vote over 9 drafts is more accurate than a single draft.
- H2. Answers on which all drafts agree are graded more accurately than the rest, so agreement can pick out the answers that need teacher review.

## Data

- SciEntsBank (SemEval-2013 Task 7), `nkazi/SciEntsBank`, CC BY 4.0, test_ua split, five categories collapsed to correct and incorrect as in the earlier run.
- A new sample of up to 200 answers with no overlap with the 200 used in the earlier short-answer grading runs, stratified the same way. If fewer are available, all the available ones are used and the number is reported.
- Sampling seed 101 (proposed, to be confirmed before committing). The sampling script is added to the repository in the same commit as the results, and the list of selected ids is published.
- The 200 earlier answers are not used for confirmation, only to check that the pipeline runs.

## Model and equipment

- Gemma 4 12B (`gemma4:12b`, Ollama ID 6114515d63c1, 11.9B parameters, Q4_K_M) on Ollama 0.40.21, on the author's laptop. The version used in the earlier runs of 11 December was not recorded at the time. The laptop model and the Ollama version are confirmed again before the first run and reported.
- Context set to 8192 tokens as in the earlier runs. Thinking is switched off in every arm except the exploratory one below.
- Prompt v1 of the earlier runs, unchanged. It is not tuned after seeing results.

## Design

- 9 independent drafts per answer, sampled at temperature 0.7, with the seed of each draft recorded.
- Majority vote over the first k drafts, for k = 1, 3, 5 and 9. The subsets are nested, so the conditions share draws.
- Reference condition: one extra run, k = 1 with temperature 0 as in the earlier runs, to separate the effect of sampling from the effect of voting.
- Counterfactual condition (reference from an unrelated question, selected with seed 102) for k = 1 and k = 9 only.
- Exploratory arm: k = 1 at temperature 0 with thinking switched on, to see whether model reasoning is a cheaper way to spend time than extra drafts. The model supports thinking and has it on by default in Ollama. The earlier runs had it off, and none of the 800 outputs of the laptop runs contains reasoning text.
- Verification by agreement. An answer is "unanimous" when all 9 drafts agree. The rest are "flagged".
- A verdict outside correct and incorrect, or an unreadable output, counts as an error and as a vote for neither class.

## Outcomes

- Primary. Accuracy of the majority vote at k = 9 against the single draft at k = 1, temperature 0.
- Secondary. Accuracy, kappa, sensitivity and specificity for each k. Accuracy among unanimous answers, accuracy among flagged answers, and the share flagged. Seconds per answer and total time per condition. Fidelity to the reference, as the share of answers judged correct that flip to incorrect under the unrelated reference.

## Planned comparisons

1. Confirmatory (one only). Accuracy at k = 9 against k = 1 at temperature 0, exact McNemar test, two-sided, alpha 0.05.
2. Descriptive, no confirmatory claim. Accuracy among unanimous against flagged answers, with bootstrap 95% intervals (2000 resamples, seed 1). Accuracy as a function of k.
3. Descriptive. Time cost per answer for each k and for the thinking arm. Accuracy of the thinking arm against k = 1 and k = 9, with no confirmatory claim.

Any other comparison made later is reported as unplanned.

## Time budget

Based on about 4 seconds per answer for one draft on the laptop in the earlier run, 9 drafts for 200 answers should take about 2 hours, and the counterfactual condition about the same again. The budget is a night of laptop time. The thinking arm is not estimated, because the length of the reasoning is unknown. Its time is measured and reported.

## Exclusions and stopping

- No answers are excluded after seeing results.
- If a run fails midway it is resumed, not restarted with different settings.
- A single run of the whole design. No repeated runs are planned.

## Reporting

Results go to this repository as a preliminary run, with the configuration sheet and the scripts. If the result supports a paper, the confirmatory analysis is reported in the paper as defined here.

## Known limitations

One model, one task, one corpus that has been public since 2013, and a single run. Agreement among drafts of the same model can be high and still wrong.
