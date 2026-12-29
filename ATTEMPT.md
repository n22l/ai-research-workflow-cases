# Why the shortlist missed two runs

The archived example uses a two-field filter. The original file is preserved in archived-v7.txt (SHA-256 e6e67496a0b452ac830a529a3e72e4731a9518bb38a1e95e057f390a792b174a).

The rule skips a row with yes and zero warnings. It works for a fictional two-field filter. It cannot establish that any real run is fit to omit. The replay used the old function without edits on three new fictional records projected into the old schema. See legacy-input.json and legacy-output.txt. The run kept only M2. It omitted N1 (reader placeholders) and M1 (separate message and failed covariance flag). The old function also rejects tuples. No actual model failure was observed.

## Reproduce after inspecting the archived source

Using Python 3.12 in this folder, with the standard library only:

    python -B -c "import runpy; m=runpy.run_path('archived-v7.txt'); print(m['report']('legacy-input.json',focus=True))"

Do not use the archived example for decisions. The current lesson keeps all records and identifies what to inspect. Its input is a teaching schema, not a direct parser for real objects. The version-specific evidence is linked in SOURCES.md.

## Hand-worked AUC illustration

The separate fictional points (0,0), (1,4), (3,2), in hours and mg/L, give interval areas of 2 and 6 mg h/L by linear trapezoids: total 8 mg h/L over hours 0-3. This is a teaching calculation, not a captured assistant response. The second interpolation method is worked in [ANSWERS.md](ANSWERS.md).

For an actual recorded first AI response on the filtering question, see [TRIAL-01.md](TRIAL-01.md). Its prompt, unchanged response, checking procedure and limitations are kept separate from this archived replay.
