# Worked answers

1. Keep all three records visible. The archived shortlist retains M2 only. For N1 ask for the original log because these two values are fixed in the inspected path. For M1 request the covariance details, whether the step was required, and the actual message. For M2 inspect the unsuccessful minimization and warning. Other versions require fresh evidence. An empty field cannot establish model validity.
2. First interval: 1 × (0 + 4)/2 = 2. Second: 2 × (4 + 2)/2 = 6. Total = 8 mg·h/L over hours 0–3. The second interval is twice as wide. A mean of three observations is not the area.
   - If the decline follows an exponential curve, linear-up/log-down gives 2 + 2 × (4 − 2)/ln(4/2) = 7.77078 mg·h/L. Both use the same rising interval. Only the positive falling segment differs. The local example uses linear interpolation when either endpoint is zero.
   - Ask the analyst which method the plan specified for hours 0–3 and whether the table heading states it. Do not average the results, infer total exposure, conclude bioequivalence or recommend a dose.
3. Sort and divide by 1000. The original table returns, so the normalized result is 8 mg·h/L, or 8000 microgram·h/L. Doubling the supplied values gives 16 mg·h/L by arithmetic. This does not imply dose proportionality. Ask about duplicate times before proceeding.
4. Example handoff: “The fictional series gives 8 mg·h/L by linear trapezoids over hours 0–3. I would reuse the fixed calculation with paper checks for this task and confirm interval, units and settings before comparing another tool.” A short task may need no agent. The PMxAgent architecture allows an agent to call an R tool. An assistant can propose steps, but the person must confirm the method. The local script is not PMxAgent. A blocked installation is an access finding, not a failed calculation.

## Optional exercise answer key - open after your first attempt

For the optional exercise in LESSONS.md, use linear interpolation over hours 0-5. The first width is 2 h: 2 x (0 + 6)/2 = 6 mg h/L. The second width is 3 h: 3 x (6 + 3)/2 = 13.5 mg h/L. Total: **19.5 mg h/L**.

Sorting (5,3000), (0,0), (2,6000) by hour and dividing concentrations by 1000 restores the original mg/L observations. The same linear area is **19.5 mg h/L**, equivalent to 19500 microgram h/L.

Replacing only the hour-5 concentration with 1000 micrograms/L gives 1 mg/L at hour 5. The first interval still contributes 6 mg h/L; the second contributes 3 x (6 + 1)/2 = 10.5 mg h/L. The new total is **16.5 mg h/L**. This change says nothing about a dosing intervention.

Before comparing tools, confirm the same observations, time window, time and concentration units, interpolation method, and handling of missing or duplicate times. Require no extrapolation beyond hour 5. A response that uses the original 0-3 h example, reports an average concentration as an area, or changes the requested method needs correction. A bare correct number without the requested interval reasoning is incomplete.

There is no expected personal response for access, verification effort or willingness to reuse. Report what occurred, including a blocked route. These arithmetic checks establish the reference answers for this exercise; they do not establish assistant performance, learner outcomes or sustained adoption.
