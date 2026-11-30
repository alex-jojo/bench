# Multi-select rule learning

The four environments use interactive tool episodes with hidden step rewards by default. Each instance has 20 training trajectories and 12 held-out work orders. For single-response selection, choose `--protocol selection` and use the [set grader](../../multi_select/__init__.py). Archived runs use their original protocol.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Gift-box packing](gift-box/README.md) | GB01–GB12 | [GB01](../../gift_box_env/data/GB01/public/training/trajectories.jsonl) | [GB01](../../gift_box_env/data/GB01/public/test/questions.jsonl) | [Protocol](../../multi_select/README.md) · [Grader](../../gift_box_env/core.py) |
| [Supplier review](supplier-review/README.md) | PR01–PR12 | [PR01](../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/training/trajectories.jsonl) | [PR01](../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/test/questions.jsonl) | [Protocol](../../multi_select/README.md) · [Grader](../../parallel_review_env/suite.py) |
| [Meeting-room setup](meeting-room/README.md) | MR01–MR12 | [MR01](../../meeting_room_env/data/MR01/public/training/trajectories.jsonl) | [MR01](../../meeting_room_env/data/MR01/public/test/questions.jsonl) | [Protocol](../../multi_select/README.md) · [Grader](../../meeting_room_env/core.py) |
| [Onboarding letters](onboarding-letter/README.md) | OL01–OL12 | [OL01](../../onboarding_letter_env/data/OL01/public/training/trajectories.jsonl) | [OL01](../../onboarding_letter_env/data/OL01/public/test/questions.jsonl) | [Protocol](../../multi_select/README.md) · [Grader](../../onboarding_letter_env/core.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
