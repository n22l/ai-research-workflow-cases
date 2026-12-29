# Sources, scope and licenses

## Software evidence

The following public references were opened and checked on 2026-12-29. Observations about Pharmpy apply to the stated version and code path; inspect other versions separately.

- [Pharmpy 2.4.0 nlmixr reader](https://github.com/pharmpy/pharmpy/blob/v2.4.0/src/pharmpy/tools/external/nlmixr/run.py): parse_modelfit_results assigns minimization_successful=True and warnings=[] with comments that parsing remains to be implemented. These fields cannot establish the actual status of an nlmixr fit in that path.
- [Pharmpy 2.4.0 NONMEM reader](https://github.com/pharmpy/pharmpy/blob/v2.4.0/src/pharmpy/tools/external/nonmem/results.py#L466-L506): covariance status, warnings and warning_messages are separate fields. Their meaning depends on the original run and applicability of each step.
- [PMxAgent](https://github.com/PeterBloomingdale/pmxagent) exposes R functions as agent-callable tools. Its README credits Peter Bloomingdale as software author. Its [license file](https://github.com/PeterBloomingdale/pmxagent/blob/main/LICENSE) states: "Copyright (C) 2026 Generate Biomedicines. All rights reserved." PMxAgent uses AGPL-3.0-only; its code and runtime results are not bundled here. Authorship, copyright ownership and endorsement are distinct.

## What the examples establish

N1, M1 and M2 are fictional teaching records, not live Pharmpy output. The archived replay and the checks on the captured trial code use those fictional records. No actual model failure was observed. A two-field filter cannot certify a model or show that an omitted run is safe to ignore.

The finite concentration-time examples demonstrate interpolation, unit conversion and checking a stated interval. They cannot establish total exposure, bioequivalence, dose proportionality or a dosing recommendation. No live PMxAgent or Pharmpy execution is reported.

[TRIAL-01.md](TRIAL-01.md) records one observed first response from a fresh logged-out ChatGPT session, including the unchanged visible response and its limitations. The model identifier was not exposed by the interface. This is one case, not an accuracy estimate, blinded benchmark or completed adoption study. Operator observations about access and verification are not participant findings. The separate optional AUC exercise has no recorded assistant trial.

An individual leads this teaching project. Any medical research collaboration is conditional on applicable approvals and a qualified reviewer; none is confirmed. No sponsorship, award or live clinical evaluation is claimed.

## Copyright and licenses

Copyright 2026 n22l.

Original software is licensed under [Apache 2.0](LICENSE). Documentation and fictional inputs are licensed under [CC BY 4.0](LICENSE-docs). Preserve attribution and license notices, link to the source and license, and indicate modifications. Both license texts are retained unchanged. Linked projects retain their own authorship and terms; no external software source is redistributed here and no affiliation or endorsement is implied.

## AI assistance

AI tools assisted with drafting, editing and preparing these teaching materials. Executed checks, source inspection and observed model output are identified separately. The captured trial response is preserved as an observation, including its errors; it is not advice to use its filter for real decisions.
