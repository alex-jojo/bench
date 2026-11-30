# Dependency environments

Each instance defines prerequisites and acceptance rules. The grader runs the environment through submission or termination. Use the [runner-native trajectories](../../dependency_trajectories/README.md) for Workshop, Grouped Ledger, Component Upgrade and its export-only variant. For the released Workshop suite, use its version-matched runtime.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Workshop processing](workshop/README.md) | W01–W12 | [W01](../../storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data/public/instances/W01/TRAINING20.jsonl) | [W01](../../storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data/evaluation/W01/QUESTIONS_12.json) | [Protocol](../../workshop_suite12_gpu6_20261109_v1/runtime/suite_adapter.py) · [Grader](../../workshop_suite12_gpu6_20261109_v1/runtime/workshop.py) |
| [Grouped ledger](grouped-ledger/README.md) | R01–R12 | [R01](../../report_refresh_env/data/grouped_training_v10/public/instances/R01/TRAINING20.jsonl) | [Paired orders](../../report_refresh_env/data/grouped/evaluation/WORK_ORDERS.json) | [Protocol](../../report_refresh_env/protocol.py) · [Grader](../../report_refresh_env/grouped.py) |
| [Component upgrade](component-upgrade/README.md) | CU01–CU12 | [CPU replay generator](../../component_upgrade_env/install_dataset.py) | [Order definitions](../../component_upgrade_env/install_dataset.py) | [Protocol](../../component_upgrade_env/installation.py) · [Grader](../../component_upgrade_env/installation.py) |
| [Export-only component upgrade](export-only/README.md) | CU01S | [CU01S](../../component_upgrade_single_env/data/fixtures_v6/public/training.jsonl) | [CU01S](../../component_upgrade_single_env/data/fixtures_v6/public/questions.json) | [Protocol](../../component_upgrade_single_env/data/fixtures_v6/public/interface.json) · [Grader](../../component_upgrade_single_env/core.py) |
| [Floor plan](floor-plan/README.md) | FP01–FP12 | [External histories](floor-plan/README.md) | [FP01](../../floor_plan_env/data/evaluation/FP01/QUESTIONS_12.json) | [Protocol](../../floor_plan_env/design/instance-variants.md) · [Grader](../../floor_plan_env/protocol.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
