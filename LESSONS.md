# Four decisions for a report reader

A clinical pharmacology fellow or research pharmacist may receive a model summary before a study meeting. A medical writer may need to reconcile two exposure tables before drafting a report. These learners can read a time series but rarely code. NONMEM fits statistical models to data. A human reads the resulting report. A software reader such as Pharmpy extracts fields from output files. The first task is to ask the modeler for missing evidence. The next task uses a separate fictional series and requires no NONMEM installation.

Use a pencil. An approved assistant is optional. Keep inputs fictional. Before each prompt, write one condition the answer must meet. Afterward, explain the tool’s contribution, decide what to share and record any step you could not complete.

## 1. Decide what information to request

You have three fictional records from different readers. N1 comes from the Pharmpy 2.4.0 nlmixr path that supplies fixed success and empty warnings. M1 and M2 use the NONMEM teaching format.

| ID | Flag | Warnings | Other information |
|---|---|---|---|
| N1 | yes | empty | status and warnings are placeholders |
| M1 | yes | empty | covariance step failed, one separate message |
| M2 | no | one | covariance step unknown |

Write a rule about unverified fields. Read [the actual earlier output](legacy-output.txt). Which records disappeared? Consult [the source guide](SOURCES.md). What would you request from a colleague?

Prompt to try: “Using the table above, keep every record. Separate observed values from placeholders. Tell me what evidence to request for each run. Do not decide whether a model is valid.”

Change N1’s version to an unexamined version. What can you still conclude?

## 2. Ask for an exposure summary

AUC summarizes drug exposure across a stated time window. Before comparing formulations in a report, check whether both tables use the same window, units and method. A peak alone cannot tell you how long concentrations stayed high. Here you are reconciling two calculations on the same samples.

Three fictional concentrations are 0, 4 and 2 mg/L at 0, 1 and 3 hours. Define the area under the concentration-time curve (AUC) from hour 0 through hour 3. For this exercise use a straight line between points. On paper multiply each interval width by its average concentration, then add. Write the units before prompting.

Prompt: “For (hours, mg/L) pairs (0,0), (1,4), (3,2), show the linear trapezoids and total AUC from 0 to 3 h. State assumptions and units. Do not extrapolate.”

A second table says 7.77 mg·h/L. Before changing it, ask which rule applies on the decline. Request the analysis plan and check [the illustrative worked example](ATTEMPT.md). Write the question you would send to the analyst.

Compare each interval with your answer. Which part did the assistant explain? Could you complete this task with a calculator?

## 3. Repeat on a changed file

Predict whether changing the order or units changes the physical quantity. Use these rows in hours and micrograms/L: (3,2000), (0,0), (1,4000). One mg is 1000 micrograms.

Prompt: “Sort by time, normalize concentrations to mg/L, explain each conversion and report linear AUC over the observed interval. If times repeat, stop and ask how to handle them.”

Repeat with every concentration doubled. Explain why this mathematical change says nothing about changing a dose. Try a duplicate time. Record where you needed help.

## 4. Choose the route you would use again

Use the original three points. Ask an assistant for a calculation plan and readable result. Compare that response with the fixed local calculation in ANSWERS.md or lesson.py. Do not run unreviewed code. Then inspect the PMxAgent README linked in SOURCES.md. Identify the agent, the R tool and the person who chooses the method.

For a future PMxAgent trial, check Git, Docker permissions, the client, authentication, input schema and method settings. Require matching observed interval, units and linear method before comparing numbers. Record a blocked or noncomparable trial honestly. No PMxAgent output is supplied here.

Write a two-sentence handoff with the result, method, limits and what you would use next time. Would your choice change for a colleague without installation rights?

## Optional fresh AI practice exercise

This exercise uses different fictional observations from the core lesson. It is a practice evaluation protocol, not a completed trial or independent benchmark. No assistant response or learner findings are supplied. The public answer key is not a blinded reference.

Before opening the optional answer section in ANSWERS.md, predict the interval widths and units on paper. If using an assistant, start a new session with only the prompt below. Do not upload this repository, the answer key, private files or patient data. Record whether you had already seen the key; that limits what can be inferred from the attempt. If no approved assistant is available, complete the paper route and mark the AI route unavailable.

**Prompt for the first attempt**

> Use only these fictional (hours, mg/L) observations: (0,0), (2,6), (5,3). Calculate AUC from hour 0 through hour 5 using linear trapezoids. Show each interval width, interval area, total and units. Do not extrapolate, infer dose proportionality or recommend a dose. Explain what must match before comparing this result with another tool. Do not write or execute code.

Save the first response locally before any follow-up. Check it against your paper calculation, then open the separate optional answer section. Record discrepancies before requesting a correction; do not replace the first response with a polished final answer.

**Transfer prompt**

> Repeat the linear AUC calculation for these fictional (hours, micrograms/L) observations: (5,3000), (0,0), (2,6000). Explain sorting and unit conversion. Then replace only the hour-5 observation with 1000 micrograms/L and recalculate over the same window. If any times are duplicated, stop and ask how they should be handled.

Use the fixed auc function only after the paper check and only with reviewed code. Changing supplied observations is an arithmetic exercise; it is not evidence about changing a dose.

**Private observation record - leave blank until you try it**

| Item | Your observation |
|---|---|
| Date; route; tool/model/version if available | |
| Had you seen the key? What context was supplied? | |
| First response, saved locally without edits | |
| Time to first answer; time spent verifying | |
| Interval, units, method and arithmetic discrepancies | |
| Corrections attempted; hints or key used | |
| Access, cost or permission barrier; first blocked step | |
| Workaround and its tradeoff | |
| Would you reuse this route for a similar task? Why? | |
| What would you need to check next time? | |

Keep transcripts, identities and any costs in private notes. Record unavailable information as unknown. Do not upload this record or infer how common a barrier is from one attempt. A willingness to reuse the route is not evidence of sustained adoption. A successful corrected answer does not establish first-attempt accuracy or general AI capability.
