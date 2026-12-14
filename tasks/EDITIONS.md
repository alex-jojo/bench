# English benchmark datasets

The [task catalog](README.md) lists the maintained environments, public inputs and native graders. The [published skill index](../skills/README.md) locates the historical Qwen leaves. Run commands from the root of this checkout.

## Four-to-eight-call training histories

The four interactive multi-select environments, Workshop, Grouped Ledger, Component Upgrade and Floor Plan use twenty public training histories per instance. Each history records four to eight tool calls, including a terminal submission when one occurs. Each instance has ten successful and ten failed histories. The [multi-select verifier](multi_select/suite/verify_training.py) and the [dependency verification report](dependency/trajectories/data/verification.json) cover rule recovery from public evidence. To reproduce evaluations or frozen skills that used the previous short histories, check out [the previous revision](https://github.com/alex-jojo/bench/tree/d5c94de6e047fc527566ed868cee441adbfe8e3c).

## Boolean rule classification

The [family guide](boolean/suite/README.md) groups the balanced MX, OD, CO and HT datasets and documents their native prompt and submission formats.

| Dataset | Primary entry point |
| --- | --- |
| Email | `experiments/skill_experiments/configs/mail_mixed.json` |
| Checkout | `tasks/boolean/checkout-promotions/source/` |
| Code review | [Balanced](boolean/code-review-routing/source/data12_balanced/) and [mixed](boolean/code-review-routing/source/data12_mixed/) datasets |
| Hotel booking | [English test questions](boolean/hotel-booking/source/public/en/Questions.md) and [scoring instructions](boolean/hotel-booking/README.md) |

## Multi-select rule learning

[Meeting Room v2](multi_select/meeting-room/README.md) starts every booking with all devices off. Each call enables one device permanently or confirms readiness. The new training histories and the replacement bookings Q10 and Q12 use this protocol. To reproduce earlier switch-based runs, use the [last v1 checkout](https://github.com/alex-jojo/bench/tree/ed910bae794c4bdc0a86acd123afe4abaea98bd5) with its original skills and data.

The [multi-select guide](multi_select/suite/README.md) lists the four datasets, the shared single-response evaluator and paired baseline results for all 576 cases. Each instance provides 20 historical trajectories and 12 held-out profiles.

## Dependency environments

| Dataset | Primary entry point | Evaluation data |
| --- | --- | --- |
| Workshop processing (W01–W12) | [Workshop guide](dependency/workshop/README.md) | [Version-matched workshop dataset](dependency/workshop/editions/workshop_suite12_gpu6_20261109_v1/data/) |
| Grouped ledger report preparation (R01–R12) | [Report preparation guide](dependency/grouped-ledger/README.md) | [Grouped ledger v10 work orders](dependency/grouped-ledger/source/data/grouped/evaluation/WORK_ORDERS.json) |
| Component upgrade (CU01–CU12) | [Component installation](dependency/component-upgrade/README.md) | [Current training generator and held-out orders](dependency/component-upgrade/source/install_dataset.py) |
| Floor plan (FP01–FP12) | [Office conventions](dependency/floor-plan/README.md) | [Released work orders](dependency/floor-plan/source/data/evaluation/) |

The versioned workshop dataset uses the original W12 mechanism and the [matching driver](dependency/workshop/editions/workshop_suite12_gpu6_20261109_v1/runtime/). The revised W12 definition and its tests live in `tasks/dependency/workshop/source/`. Pair the dataset with its matching backend.

## One-step state prediction

| Dataset | Primary entry point |
| --- | --- |
| Board transitions | `experiments/skill_experiments/configs/puzzle.json` |
| Tank transitions | [Tank guide](state_prediction/tank/README.md) |
| Queue Editor | [Queue guide](state_prediction/queue-editor/README.md) |
| Rail Junction | [Counterfactual split](state_prediction/rail-junction/README.md) |


## Additional English datasets

The single-organization supplier benchmark uses `experiments/skill_experiments/configs/pr01.json`. The eight-check X/Y experiment has its own `tasks/multi_select/supplier-review/editions/pr01_xy_english/config.json` and runtime. The original [P01 twelve-question dataset](../storage/datasets/p01_state_prediction_v1/) supports the legacy runner. The [archive index](../archives/README.md) lists the two later 30-question P01 editions and the early PR01 twelve-question test.

## Frozen skills and verification

For new shared-rule comparisons, generate fresh Qwen leaves and build SkillPyramid with the [baseline comparison runners](../baselines/README.md). The snapshot runner below reuses hash-locked historical leaves. Its build, per-question creation and answer requests use the current public rules.

For native runs with the published leaves, use `archives/skillpyramid_prompt_split_20261114_161919/run.py` with a fresh output directory. The runner checks the public input snapshot and seed hashes before inference. To replay the published baselines, supply the server's `storage/skill_pyramid/mail_core12_english_v1/` and `storage/skill_pyramid/english_seeds_v1/` at those paths. Then run:

```sh
python -B archives/skillpyramid_prompt_split_20261114_161919/check_creation.py
python -B evaluation/verification/verify_release.py --out results/english-with-seeds.json
```

Use `--fixtures-only` to check the distributed tasks without the external mail skills. Model runs also require local weights and endpoint settings. For native GPU runs, use the physical index for `--gpu` and the corresponding UUID for `CUDA_VISIBLE_DEVICES`. Historical model outputs and per-file archive manifests remain in experiment storage. The Git tag `english-20261115` identifies the original publication.
