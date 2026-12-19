# Published frozen skills

## Model collections

The Qwen collections cover 192 planned instances across 16 environments. The Sol and Astra collections cover the first instance of each environment. Each collection links the generated artifacts and their coverage and checksums.

| Qwen3-4B | Qwen3-8B | Qwen3-14B | GPT-6.2 Sol | GPT-6.2 Astra |
| --- | --- | --- | --- | --- |
| [4b skill](4b%20skill/) | [8b skill](8b%20skill/) | [14b skill](14b%20skill/) | [sol high](sol%20high/) | [Astra xhigh](Astra%20xhigh/) |

## Qwen3-8B SkillState

Browse the [192 frozen L2 skills](8b%20skill/skillstate/L2/README.md) by environment and instance. The [L2 coverage record](8b%20skill/skillstate/L2/coverage.json) links each output to its source L1 selection.

See the [L1 card index](8b%20skill/skillstate/README.md) for original drafts, selections after cross-verification and unresolved counts by instance. These intermediate cards have their own [coverage record](8b%20skill/skillstate/coverage.json) and [checksums](8b%20skill/skillstate/SHA256SUMS), separate from the frozen model collections.

## English seed collections

The English edition documents four collections of Qwen skills used as leaves for SkillPyramid. Each collection has 12 instances with 20 skills per instance. The original skill texts live in experiment storage. The repository ships a [SHA-256 index](snapshots/english_seed_hashes.json) for the 720 supplier, board and workshop leaves. The 240 mail leaves use the `PREPARED.json` receipt delivered with the mail collection.

| Task family | Environment and instances | Collection key | Verification source |
| --- | --- | --- | --- |
| Boolean | [Email priority](../tasks/boolean/email-priority/README.md), MX01–MX12 | `mail_mixed` | [Prepared mail receipt loader](../baselines/offline_skill_pyramid/mail.py) |
| Multi-select | [Supplier review](../tasks/multi_select/supplier-review/README.md), PR01–PR12 | `pr01_suite` | [Published hashes](snapshots/english_seed_hashes.json) |
| State prediction | [Board transitions](../tasks/state_prediction/board/README.md), P01–P12 | `puzzle` | [Published hashes](snapshots/english_seed_hashes.json) |
| Dependency | [Workshop](../tasks/dependency/workshop/README.md), W01–W12 | `workflow_dependency` | [Published hashes](snapshots/english_seed_hashes.json) |

## Locate a frozen leaf

From the repository root, print the expected files and SHA-256 digests for one instance. For mail, supply the prepared collection at its documented path to read the digests. The lookup reports whether each file is present in this checkout.

```sh
python -m skills multi_select PR01
python -m skills boolean MX01
```

The native snapshot loader expects `storage/skill_pyramid/english_seeds_v1/<collection>/prepared/groups/<collection>/<instance>/collection/L0/<trajectory>/SKILL.md`. The mail loader expects `storage/skill_pyramid/mail_core12_english_v1/prepared/groups/mail_mixed/<instance>/collection/L0/<trajectory>/SKILL.md`. Replaying a published run also requires its matching data and protocol. W12 uses the released workshop mechanism. See the [snapshot loader](../archives/skillpyramid_prompt_split_20261114_161919/english_driver.py) and [release notes](../tasks/EDITIONS.md#frozen-skills-and-verification).

## Skills produced by a new run

The [ten comparison conditions](../baselines/README.md) describe which methods use the original trajectories or a shared set of freshly generated leaves. For a new instance-wide skill, pass its frozen `SKILL.md` to the evaluator with `--skill-file`. Top-five retrieval and SkillPyramid use `--case-skills` with one `<case>/TASK_SKILL.md` per held-out case. SkillRefiner uses its selected v5 skill and matching `FROZEN.json`. A training prompt, initial skill template or reported score alone does not identify a published learned skill.
