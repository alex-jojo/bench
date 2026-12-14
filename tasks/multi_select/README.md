# Multi-select rule learning

The four environments use interactive tool episodes with hidden step rewards by default. Each of the 48 instances has twenty distinct training work orders and one trajectory per order. The five public profile attributes distinguish the orders, and no training profile appears in that instance’s twelve held-out orders. Ten trajectories succeed and ten fail under the native grader. Each contains four to eight tool calls, including submission. Run `python -m multi_select.verify_training` to replay the trajectories and verify that the public evidence uniquely determines each catalog item’s applicability among all functions of at most two of the five attributes. For single-response selection, choose `--protocol selection` and use the [set grader](suite/__init__.py). Archived runs use their original protocol.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Gift-box packing](gift-box/README.md) | GB01–GB12 | [GB01](gift-box/source/data/GB01/public/training/trajectories.jsonl) | [GB01](gift-box/source/data/GB01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](gift-box/source/core.py) |
| [Supplier review](supplier-review/README.md) | PR01–PR12 | [PR01](../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/training/trajectories.jsonl) | [PR01](../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](supplier-review/source/suite.py) |
| [Meeting-room setup v2](meeting-room/README.md) | MR01–MR12 | [MR01](meeting-room/source/data/MR01/public/training/trajectories.jsonl) | [MR01](meeting-room/source/data/MR01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](meeting-room/source/core.py) |
| [Onboarding letters](onboarding-letter/README.md) | OL01–OL12 | [OL01](onboarding-letter/source/data/OL01/public/training/trajectories.jsonl) | [OL01](onboarding-letter/source/data/OL01/public/test/questions.jsonl) | [Protocol](suite/README.md) · [Grader](onboarding-letter/source/core.py) |

MR v2 and OL v3 use structured training records with an English `initial.request`, recorded `steps` and a separate `outcome`. Their [shared formatter](suite/structured_history.py) preserves the public actions and rewards. The original conversations remain available in `public/training/chat_history_v1.jsonl`. See the [MR](meeting-room/README.md#training-records) and [OL](onboarding-letter/README.md#training-records) field guides.

### Exploratory failures in MR and OL

The [training generator](suite/training_design.py) keeps each record ID paired with the same request. It chooses ten successes whose final sets uniquely identify all eight rules. Two other orders omit one required option each. The remaining eight include the required options and try one to four unnecessary options each. These eight orders supply 16 distinct first-use zero rewards per instance, excluding submission. This is close to the roughly 15 per instance in GB and PR.

The generator reserves at least two such observations per non-universal option where possible. It prioritizes options with few available orders, then favors actions that eliminate a larger fraction of competing rules. Ties favor more diverse profiles. It compares up to eight feasible splits by how many rules the recorded actions alone identify, then by the number of remaining candidates. Only training profiles supply observations.

Regenerate buckets and skills from the corresponding histories. For the earlier single-error MR and OL training sets, use [revision 2f291deb](https://github.com/alex-jojo/bench/tree/2f291debaf80fd0200f3c3120c1870b0b4785e77). Test questions, answer keys, policies and live interfaces are unchanged.

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
