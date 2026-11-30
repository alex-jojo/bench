# Multi-select rule learning

The four environments use interactive tool episodes with hidden step rewards by default. Each instance has ten successful and ten failed training trajectories of four to eight tool calls, including submission, and twelve held-out work orders. Run `python -m multi_select.verify_training` to check the published lengths, outcomes and unique applicability rules for all 48 instances. For single-response selection, choose `--protocol selection` and use the [set grader](suite/__init__.py). Archived runs use their original protocol.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Gift-box packing](gift-box/README.md) | GB01–GB12 | [GB01](gift-box/source/data/GB01/public/training/trajectories.jsonl) | [GB01](gift-box/source/data/GB01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](gift-box/source/core.py) |
| [Supplier review](supplier-review/README.md) | PR01–PR12 | [PR01](../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/training/trajectories.jsonl) | [PR01](../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](supplier-review/source/suite.py) |
| [Meeting-room setup](meeting-room/README.md) | MR01–MR12 | [MR01](meeting-room/source/data/MR01/public/training/trajectories.jsonl) | [MR01](meeting-room/source/data/MR01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](meeting-room/source/core.py) |
| [Onboarding letters](onboarding-letter/README.md) | OL01–OL12 | [OL01](onboarding-letter/source/data/OL01/public/training/trajectories.jsonl) | [OL01](onboarding-letter/source/data/OL01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](onboarding-letter/source/core.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
