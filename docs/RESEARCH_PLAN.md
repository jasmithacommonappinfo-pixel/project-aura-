# AURA Research Plan

## Initial research questions

1. What is the end-to-end response latency under a defined test setup?
2. How accurately does the speech-recognition component transcribe a fixed test set?
3. How reliably does the interaction loop recover when a user interrupts a spoken response?

## Measurement principles

- Define each metric before collecting data.
- Keep test phrases and hardware/software conditions documented.
- Record raw observations, not only averages.
- Report sample sizes and variability.
- Separate measured results from interpretations.
- Do not claim superiority over other assistants without a fair, reproducible comparison.

## Planned metrics

- Response latency: elapsed time from end of user input to first audible response.
- Word Error Rate (WER): (substitutions + deletions + insertions) / reference word count.
- Interruption recovery: proportion of interruption trials in which the assistant stops the current response and returns to listening as designed; also record recovery time.

This file is a plan, not a report of completed experiments. No experimental results have been collected yet.
