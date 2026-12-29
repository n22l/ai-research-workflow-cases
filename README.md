# AI research workflow cases

**Public educational prototype**

Open, reproducible case studies exploring what AI-assisted research tools can do, how researchers can use them effectively, and what prevents adoption. Starting with pharmacometrics.

This individual-led educational prototype uses fictional inputs. It contains one recorded AI example and reusable exercises; it is not an independent AI benchmark or completed adoption study. No learner findings or live clinical evaluation are reported.

## What can these tools actually do?

Read [the captured first response and its check](TRIAL-01.md). The assistant supplied a two-field filter and general cautions but did not identify the nlmixr placeholder caveat. Its unchanged function retained M2 alone when replayed on the fictional teaching records. The [source evidence](SOURCES.md) explains why N1 and M1 still need review. One response does not establish how often this happens.

The [four core lessons](LESSONS.md) demonstrate the filtering limitation, finite-interval area calculations, unit conversion and choosing between an assistant and a fixed tool. The local script calculates known examples; it is not PMxAgent and does not fit models. The records illustrate selected software fields rather than reproduce real model output.

## How can researchers learn to use them effectively?

Predict on paper, try the task, check the evidence, change an input and explain what to share. Begin with [LESSONS.md](LESSONS.md), then consult the separate [answer key](ANSWERS.md). An [optional fresh AI practice exercise](LESSONS.md#optional-fresh-ai-practice-exercise) uses different fictional observations. Use its prompt in a new session without supplying the key; retain the first response before making corrections. A paper-only route is available.

Use the [case template](CASE-TEMPLATE.md) to adapt the sequence to another discipline and the [instructor sheet](TEACH.md) for self-study. The [archived replay](ATTEMPT.md) explains why all records should remain visible.

## What prevents researchers from adopting them?

The recorded trial documents operator observations: the model identifier was unavailable, copying the response required a fallback capture method, and checking required source inspection and a fictional replay. These are observations from one workflow, not evidence about how common a barrier is. No participant observations or sustained adoption are reported.

The exercises ask learners to record verification effort, access and permission barriers, hints, workarounds and willingness to reuse a workflow. Keep personal notes private. Share no patient data, credentials or private correspondence with an assistant or this repository. Only the reviewed, non-identifying trial response is included here.

## Run the fixed example offline

Use Python 3.12 in a clean folder containing the 17 repository files. Inspect lesson.py, test_lesson.py and archived-v7.txt first. Only the standard library is needed; no downloads, paid service or model account are required for the fixed calculations.

    python -B lesson.py
    python -B -m unittest discover -s . -v

Run both commands from this folder. Expect N1, M1 and M2 retained, two linear AUC values of 8 mg h/L over hours 0-3, a linear-up/log-down AUC of 7.77 mg h/L, and 22 passing tests. These checks validate the supplied examples, not clinical use or AI performance.

The optional lesson.ipynb contains the same core checks. Saved outputs and execution counts are cleared. An external review reported that all three code cells in commit 1a34e64 ran in a fresh Jupyter kernel; its execution log is not bundled here. The notebook and calculation code are unchanged since that commit. Checks performed for this update ran the code cells sequentially in Python 3.12 and do not independently verify fresh-kernel execution. If Jupyter is already installed, run it locally with this folder as the working directory. No live PMxAgent or Pharmpy execution was performed. The optional AUC exercise has no recorded assistant trial.

## From reader questions to runnable checks

Run the suite above, then find these examples in [test_lesson.py](test_lesson.py).

| Reader question | Test |
|---|---|
| Did every run reach the printed report? | `test_printed_run_inventory` |
| Are missing fields still described as unknown? | `test_unknown_fields_remain_unknown` |
| Does changing the method change the answer? | `test_known` and `test_method` |
| Does a valid change of units preserve the answer? | `test_first_hour_and_mixed_units` |

### What the calculator cannot detect

Start from the original sampling schedule (0, 1 and 3 hours) and source concentrations (0, 4 and 2 mg/L). Before running the linear calculation, predict what happens if the 1-hour row disappears or if 4,000 micrograms/L is transcribed as 4,000 mg/L.

The first damaged input gives 3 and the second gives 6,002 mg·h/L instead of 8. The test `test_input_corruption_needs_external_evidence` reproduces those consequences. It does not automatically detect corrupt data. Reconcile the times with the schedule and each value and unit with the source before sharing a result. With no source, ask the analyst.

## Scope, credit and licenses

The examples cannot approve a model, establish bioequivalence or guide dosing. The 0-3 h example does not estimate exposure beyond that window. See [sources and scope](SOURCES.md) for attribution and the scope of medical review.

Copyright 2026 n22l. Software uses [Apache 2.0](LICENSE); documentation and fictional inputs use [CC BY 4.0](LICENSE-docs). Credit contributors, link to the source and license, and indicate changes. External materials retain their terms; no external source code is bundled and no affiliation is implied.

## About the project
This independent research and educational project is maintained by a graduate student in artificial intelligence at the University of Colorado Boulder. Neither the university nor the maintainer’s employer sponsors, administers or endorses this project.
