# Current frozen skills

Use the method directories below for new runs. Each published skill has one location for its writer, method, family and instance. An empty cell means that no current artifact has been published in this checkout. Keep these inputs unset. The [archive](../archives/skills/README.md) preserves earlier skills and their receipts for replay.

The [version record](VERSION_NOTES.md) documents the 4B and 8B input replacements, the Trace2Skill archive and SkillRefiner format checks.

## Published instances

| Method | [Qwen3-8B](8b%20skill/) | [Qwen3-14B](14b%20skill/) | [Qwen3-4B](4b%20skill/) | [Sol High](sol%20high/) | [Astra XHigh](Astra%20xhigh/) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen One | 192 | 192 | 192 | | |
| Qwen Twenty | 192 | 192 | 192 | | |
| Qwen Merge20 | 192 | 192 | 192 | | |
| Top-5 retrieval | 192 | 192 | 192 | | |
| SkillPyramid | 192 | 192 | 36 | | |
| SkillOpt v4 | 192 | 192 | 12 | | |
| SkillRefiner v5 (`instance_rules_v2`) | 192 | 192 | 35 | | |
| Trace2Skill (`success_evidence`) | 180 | 180 | 192 | | |
| SkillState L2 | 192 | 192 | 24 | | |

These figures count published instances independently of held-out scoring. The benchmark has 192 instances across 16 environments. Qwen3-4B covers all 192 for five methods and a subset for the other four. Qwen3-8B and Qwen3-14B each cover all 192 for eight methods. Their Trace2Skill sets exclude FP01–FP12 because the [archived copies](../archives/skills/README.md) used the legacy success prompt. Qwen3-4B includes all twelve Floor Plan instances for every method, with [training histories that include step rewards and cumulative progress](https://github.com/alex-jojo/bench/commit/8803b996ef1ccb6483bc7e949f5bfcacdbc79142).

See the [4B](4b%20skill/coverage.json), [8B](8b%20skill/coverage.json) and [14B](14b%20skill/coverage.json) manifests for the eight baseline methods. SkillState has separate [4B L1](4b%20skill/skillstate/coverage.json), [4B L2](4b%20skill/skillstate/L2/coverage.json), [8B L1](8b%20skill/skillstate/coverage.json), [8B L2](8b%20skill/skillstate/L2/coverage.json) and [14B](14b%20skill/skillstate/coverage.json) manifests. Use the family as part of each key because different environments can share an instance ID.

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
