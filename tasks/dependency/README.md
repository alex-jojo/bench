# Dependency environments

Each instance defines prerequisites and acceptance rules. The grader runs the environment through submission or termination. Use the [runner-native trajectories](trajectories/README.md) for all five environments. Each instance has twenty distinct training work orders, one trajectory per order, ten accepted and ten failed. Each trajectory contains four to eight executed tool calls. For the released Workshop suite, use its version-matched runtime.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Workshop processing](workshop/README.md) | W01–W12 | [W01](../../storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data/public/instances/W01/TRAINING20.jsonl) | [W01](../../storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data/evaluation/W01/QUESTIONS_12.json) | [Protocol](workshop/editions/workshop_suite12_gpu6_20261109_v1/runtime/suite_adapter.py) · [Grader](workshop/editions/workshop_suite12_gpu6_20261109_v1/runtime/workshop.py) |
| [Grouped ledger](grouped-ledger/README.md) | R01–R12 | [R01](grouped-ledger/source/data/grouped_training_v10/public/instances/R01/TRAINING20.jsonl) | [Paired orders](grouped-ledger/source/data/grouped/evaluation/WORK_ORDERS.json) | [Protocol](grouped-ledger/source/protocol.py) · [Grader](grouped-ledger/source/grouped.py) |
| [Component upgrade](component-upgrade/README.md) | CU01–CU12 | [CPU replay generator](component-upgrade/source/install_dataset.py) | [Order definitions](component-upgrade/source/install_dataset.py) | [Protocol](component-upgrade/source/installation.py) · [Grader](component-upgrade/source/installation.py) |
| [Export-only component upgrade](export-only/README.md) | CU01S | [CU01S](export-only/source/data/fixtures_v6/public/training.jsonl) | [CU01S](export-only/source/data/fixtures_v6/public/questions.json) | [Protocol](export-only/source/data/fixtures_v6/public/interface.json) · [Grader](export-only/source/core.py) |
| [Floor plan](floor-plan/README.md) | FP01–FP12 | [FP01](floor-plan/source/data/public/instances/FP01/TRAINING20.jsonl) | [FP01](floor-plan/source/data/evaluation/FP01/QUESTIONS_12.json) | [Protocol](floor-plan/source/design/instance-variants.md) · [Grader](floor-plan/source/protocol.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
