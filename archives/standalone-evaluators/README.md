# Standalone evaluator archive

New held-out runs use `python -m skill_experiments eval FAMILY INSTANCE METHOD`. Both multi-select protocols are available there. Original runs retain the protocol, model settings, dataset and grader recorded in their outputs.

The [Boolean comparison](tasks/boolean/suite/evaluations/2026-11-23/README.md), [grouped ledger run](tasks/dependency/grouped-ledger/source/baselines/qwen3_4b_v10/README.md) and [floor-plan records](tasks/dependency/floor-plan/source/evaluations/) preserve the independent runners' original scores and settings. The [selection results](selection-results.md) preserve the earlier 576-case direct and given-rules comparison.

This directory preserves the retired standalone launchers and their historical tests at their original relative paths. For modules that also supplied active training inputs, prompt builders, session logic or audit helpers, the current module keeps those helpers. The complete original sources, launchers, package layout and documentation are available together at [the final revision before consolidation](https://github.com/alex-jojo/bench/tree/6ca2cd5162d6850db9e59d8bed908d55b0233f41). Use that checkout for historical reproduction.

| Previous entry point | Current command or preparation |
| --- | --- |
| Selection and four-system experiments, lanes, prefetchers, gift/room/letter pairs and the interactive trajectory CLI | `skill_experiments eval multi_select` with the default interactive protocol or explicit `--protocol selection` |
| Checkout, routing and stand-alone mail skill comparisons | `skill_experiments eval boolean` |
| Board and rail prediction runners | `skill_experiments eval state_prediction` |
| Workshop drivers, grouped ledger workers, component upgrade and floor-plan reruns | `skill_experiments eval dependency` |
| CU01S export-only upgrade | [Archived fixtures and replay instructions](../component_upgrade_single_env/v6/README.md) |
| Merge20, per-instance pyramid evaluation and the pipeline's legacy solver | Prepare frozen artifacts with the family skill commands and score the registered method with the shared evaluator |

```sh
git worktree add --detach ../bench-standalone-replay 6ca2cd5162d6850db9e59d8bed908d55b0233f41
```
