# Archived benchmark editions

The [task catalog](../tasks/README.md) lists the data and protocols for current runs. Use the edition and grader that produced a historical result when replaying it.

| Archived material | Current entry point |
| --- | --- |
| [Historical skill collections and receipts](skills/README.md) | [Current published skills](../skills/README.md) |
| Component upgrade [single-instance fixtures v1–v5](component_upgrade_env/data/), [v5 installation suite](component_upgrade_env/data/installation_suite_v5/), [single-action variant](component_upgrade_env/data/installation_suite_v5_single_action/) and [paired evaluation](component_upgrade_env/evaluations/v5_single_action_20261123/README.md) | [CU01–CU12 training generator, orders and grader](../tasks/dependency/component-upgrade/README.md) |
| Export-only component upgrade [v6 archive and replay guide](component_upgrade_single_env/v6/README.md) and [fixtures v1–v5](component_upgrade_single_env/data/) | [Component Upgrade CU01–CU12](../tasks/dependency/component-upgrade/README.md) |
| Early P01 board tests with 30 cases, [v2](data/p01_state_prediction_test30_v2/) and [balanced v3](data/p01_state_prediction_test30_balanced_v3/) | [P01–P12 board transitions](../tasks/state_prediction/board/README.md). The [original twelve-case P01 dataset](../storage/datasets/p01_state_prediction_v1/) is still used by the legacy session. |
| [Early PR01 twelve-case test](data/pr01_test12_v1/) with a six-call budget | [Supplier review suite](../tasks/multi_select/supplier-review/README.md) and [single-organization configuration](../experiments/skill_experiments/configs/pr01.json) |
| [SkillPyramid experiment scripts and public input snapshot](skillpyramid_prompt_split_20261114_161919/) | [Baseline runners](../baselines/README.md) and [published frozen skills](../skills/README.md) |
| [BR01 business lookup](2026-11-20_br01_business_lookup/README.md) | See its archive notes for the original materials and scoring. |

## Replay a historical edition

The [release notes](../tasks/EDITIONS.md#frozen-skills-and-verification) give the updated SkillPyramid commands and the required external skill collections. The runner reads the archived public inputs and the [published seed hashes](../skills/snapshots/english_seed_hashes.json).

If a command or manifest requires the original paths or script hashes, create a checkout of the [revision before the move](https://github.com/alex-jojo/bench/tree/08c68acedb5d60d6bf5e3caf39234622850a7cf7) and run the command there.

```sh
git worktree add --detach ../bench-before-archive 08c68acedb5d60d6bf5e3caf39234622850a7cf7
```

[Standalone evaluators](standalone-evaluators/README.md) records the retired model-running commands and their exact replay revision.
