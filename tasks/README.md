# Task catalog

Select a family, then an environment. Each environment folder has a guide to its public training evidence, held-out cases, execution protocol and native grader. Its `source` link opens the implementation at the path used by existing Python imports and launchers. Run examples from the repository root unless the guide names a different working directory.

| Family | Environments | What the solver submits |
| --- | --- | --- |
| [Boolean classification](boolean/README.md) | Email priority, checkout promotions, code review routing, hotel booking | One allowed label |
| [Multi-select](multi_select/README.md) | Gift-box packing, supplier review, meeting rooms, onboarding letters | Tool actions leading to a final submission under the interactive protocol |
| [Dependency](dependency/README.md) | Workshop, grouped ledger, component upgrade, floor plan, plus the CU01S export-only variant | An accepted work order after satisfying its prerequisites |
| [State prediction](state_prediction/README.md) | Board, tank, queue editor, rail junction | The complete next state after one action |

All 16 main environments have 12 instances. The additional export-only variant has one. Identify an instance with its family: `dependency R01` is a ledger and `state_prediction R01` is a railway. The [release notes](../ENGLISH_EDITION.md) identify legacy suites, including the single-organization supplier benchmark. [BR01](../archives/2026-11-20_br01_business_lookup/README.md) is archived.

To compare methods on a selected instance, use the [baseline guide](../baselines/README.md) and [shared evaluator](../evaluation/README.md).
