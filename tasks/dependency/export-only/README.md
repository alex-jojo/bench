# CU01S export-only component upgrades

**CU01S** · [Training histories](../../../component_upgrade_single_env/data/fixtures_v6/public/training.jsonl) · [Held-out cases](../../../component_upgrade_single_env/data/fixtures_v6/public/questions.json) · [Protocol](../../../component_upgrade_single_env/data/fixtures_v6/public/interface.json) · [Grader](../../../component_upgrade_single_env/core.py) · [Native package](../../../component_upgrade_single_env/)

CU01S uses the v6 export-only fixtures and a separate installation objective.

See the [runner-native training logs and test verification](../../../dependency_trajectories/README.md) for the scripted CPU trajectories.

The seven components form a single path from Export through PDF, Layout, Text, Font and Glyph to Runtime. The release requirements on these six edges match CU01. The executable feature check renders the same sample document through Export.

Each condition receives the initial installation, available releases, pins, target releases and optimization objective. Given rules adds the complete compatibility table. Both conditions use three tool calls per case and 4,096 output tokens per call. A check evaluates a temporary proposal. A submission is terminal and applies all listed changes to the initial installation. A passing submission must satisfy the feature check, constraints and optimum. The runner, sampling settings and response handling follow the original GPU 7 evaluation.

The user message contains the target, installed state, requirements, pins, objective, tool schemas, submission tool and remaining calls. The given-rules condition adds a plain-English rule for each release to `reference_context`. The v6 prompt directs the model to check the full installation, discard infeasible configurations before comparing objectives, and emit the action immediately after checking. Both tools take the full set of differences from the starting installation. The released [v6 fixtures](../../../component_upgrade_single_env/data/fixtures_v6/) are used for training and evaluation. [Fixtures v1–v5](../../../archives/component_upgrade_single_env/data/) are available for historical comparisons.

## Relationship to CU01

Q01, Q03 and Q07 through Q12 project the original work orders onto the export chain. Q11 and Q12 drop pins on components absent from this edition. Q02 replaces the original preview pin with a runtime pin. Q04 replaces the screen pin with a font pin. Q05 and Q06 replace the preview upgrade target with an export upgrade. Those four redesigned work orders are reported separately for comparisons with the original graph.

## Usage from the bench repository root

```sh
.venv/bin/python -B -m component_upgrade_single_env verify
.venv/bin/python -B -m component_upgrade_single_env show CU01S-Q01 --condition given_rules
.venv/bin/python -B -m component_upgrade_single_env play CU01S-Q02
.venv/bin/python -B -m component_upgrade_single_env.run --url http://127.0.0.1:18308 --out results/cu01s-v6
.venv/bin/python -B -m component_upgrade_single_env audit results/cu01s-v6
```

The public fixtures contain twelve work orders in six pairs and twenty deterministic training replays. Training replays are excluded from both model conditions. The private fixtures include the answer key, mechanism, rule card and verification results. The offline verifier checks all 432 installations, all accepted solutions and the replayed training evidence.
