# Archived CU01S export-only component upgrade

**CU01S** · [Training histories](source/data/fixtures_v6/public/training.jsonl) · [Held-out cases](source/data/fixtures_v6/public/questions.json) · [Protocol](source/data/fixtures_v6/public/interface.json) · [Grader](source/core.py) · [Native package](source/)

CU01S used the v6 export-only fixtures and a separate installation objective. The archive preserves the environment source and data for historical replay. The maintained suite is [Component Upgrade CU01–CU12](../../../tasks/dependency/component-upgrade/README.md).

The [runner-native training logs](export_only.zip), [training question index](training_questions.jsonl) and [verification report](verification.json) preserve the twenty CPU trajectories and their public-evidence verification.

The seven components form a single path from Export through PDF, Layout, Text, Font and Glyph to Runtime. The release requirements on these six edges match CU01. The executable feature check renders the same sample document through Export.

Each condition receives the initial installation, available releases, pins, target releases and optimization objective. Given rules adds the complete compatibility table. Both conditions use three tool calls per case and 4,096 output tokens per call. A check evaluates a temporary proposal. A submission is terminal and applies all listed changes to the initial installation. A passing submission must satisfy the feature check, constraints and optimum. The runner, sampling settings and response handling follow the original GPU 7 evaluation.

The user message contains the target, installed state, requirements, pins, objective, tool schemas, submission tool and remaining calls. The given-rules condition adds a plain-English rule for each release to `reference_context`. The v6 prompt directs the model to check the full installation, discard infeasible configurations before comparing objectives, and emit the action immediately after checking. Both tools take the full set of differences from the starting installation. The released [v6 fixtures](source/data/fixtures_v6/) are used for training and evaluation. [Fixtures v1–v5](../data/) are available for historical comparisons.

## Relationship to CU01

Q01, Q03 and Q07 through Q12 project the original work orders onto the export chain. Q11 and Q12 drop pins on components absent from this edition. Q02 replaces the original preview pin with a runtime pin. Q04 replaces the screen pin with a font pin. Q05 and Q06 replace the preview upgrade target with an export upgrade. Those four redesigned work orders are reported separately for comparisons with the original graph.

## Replay from the bench repository root

```sh
python -B -m archives.component_upgrade_single_env.v6.source verify
python -B -m archives.component_upgrade_single_env.v6.source show CU01S-Q01 --condition given_rules
python -B -m archives.component_upgrade_single_env.v6.source play CU01S-Q02
python -B -m archives.component_upgrade_single_env.v6.source build results/cu01s-fixtures
```

For the historical shared-evaluator protocol, use [the last published layout with CU01S registration](https://github.com/alex-jojo/bench/tree/2df8ded5e3a732c98dafe9578c4f14be3572fcce). For an existing model run, use the source revision recorded in that run when checking source hashes.

The public fixtures contain twelve held-out work orders in six pairs and twenty training replays. Each training order allows eight calls. Its recorded trajectory contains three to seven distinct temporary checks and one submission. A failed training check reports the first incompatible component link. The ten successful and ten failed episodes identify the full chain and every compatible release pair. Training replays are excluded from both model conditions. The private fixtures include the answer key, mechanism, rule card and verification results. The offline verifier checks all 432 installations, all accepted solutions and the replayed training evidence.
