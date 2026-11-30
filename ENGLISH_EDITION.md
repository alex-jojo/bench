# English benchmark datasets

The [task catalog](tasks/README.md) lists the maintained environments, public inputs and native graders. The [published skill index](skills/README.md) locates the historical Qwen leaves. Run commands from the root of this checkout.

## Boolean rule classification

The [family guide](bool/README.md) groups the balanced MX, OD, CO and HT datasets and documents their native prompt and submission formats.

| Dataset | Primary entry point |
| --- | --- |
| Email | `skill_experiments/configs/mail_mixed.json` |
| Checkout | `order_checkout_env/` |
| Code review | [Balanced](code_review_routing_pilot/data12_balanced/) and [mixed](code_review_routing_pilot/data12_mixed/) datasets |
| Hotel booking | [English test questions](hotel_booking_env/public/en/Questions.md) and [scoring instructions](tasks/boolean/hotel-booking/README.md) |

## Multi-select rule learning

The [multi-select guide](multi_select/README.md) lists the four datasets, the shared single-response evaluator and paired baseline results for all 576 cases. Each instance provides 20 historical trajectories and 12 held-out profiles.

## Dependency environments

| Dataset | Primary entry point | Evaluation data |
| --- | --- | --- |
| Workshop processing (W01–W12) | [Workshop guide](tasks/dependency/workshop/README.md) | [Version-matched workshop dataset](workshop_suite12_gpu6_20261109_v1/data/) |
| Grouped ledger report preparation (R01–R12) | [Report preparation guide](tasks/dependency/grouped-ledger/README.md) | [Grouped ledger v10 work orders](report_refresh_env/data/grouped/evaluation/WORK_ORDERS.json) |
| Component upgrade (CU01–CU12) | [Component installation](tasks/dependency/component-upgrade/README.md) | [Current training generator and held-out orders](component_upgrade_env/install_dataset.py) |
| Floor plan (FP01–FP12) | [Office conventions](tasks/dependency/floor-plan/README.md) | [Released work orders](floor_plan_env/data/evaluation/) |
| Export-only component upgrade (CU01S) | [Single-chain installation](tasks/dependency/export-only/README.md) | [v6 fixtures](component_upgrade_single_env/data/fixtures_v6) |

The versioned workshop dataset uses the original W12 mechanism and the [matching driver](workshop_suite12_gpu6_20261109_v1/runtime/). The revised W12 definition and its tests live in `workflow_dependency_env/`. Pair the dataset with its matching backend.

## One-step state prediction

| Dataset | Primary entry point |
| --- | --- |
| Board transitions | `skill_experiments/configs/puzzle.json` |
| Tank transitions | [Tank guide](tasks/state_prediction/tank/README.md) |
| Queue Editor | [Queue guide](tasks/state_prediction/queue-editor/README.md) |
| Rail Junction | [Counterfactual split](tasks/state_prediction/rail-junction/README.md) |


## Additional English datasets

The single-organization supplier benchmark uses `skill_experiments/configs/pr01.json`. The eight-check X/Y experiment has its own `pr01_xy_english/config.json` and runtime. The original [P01 twelve-question dataset](data/p01_state_prediction_v1/) supports the legacy runner. The [archive index](archives/README.md) lists the two later 30-question P01 editions and the early PR01 twelve-question test.

## Frozen skills and verification

For new shared-rule comparisons, generate fresh Qwen leaves and build SkillPyramid with the [baseline comparison runners](baselines/README.md). The snapshot runner below reuses hash-locked historical leaves. Its build, per-question creation and answer requests use the current public rules.

For native runs with the published leaves, use `archives/skillpyramid_prompt_split_20261114_161919/run.py` with a fresh output directory. The runner checks the public input snapshot and seed hashes before inference. To replay the published baselines, supply the server's `storage/skill_pyramid/mail_core12_english_v1/` and `storage/skill_pyramid/english_seeds_v1/` at those paths. Then run:

```sh
python -B archives/skillpyramid_prompt_split_20261114_161919/check_creation.py
python -B verification/verify_release.py --out results/english-with-seeds.json
```

Use `--fixtures-only` to check the distributed tasks without the external mail skills. Model runs also require local weights and endpoint settings. For native GPU runs, use the physical index for `--gpu` and the corresponding UUID for `CUDA_VISIBLE_DEVICES`. Historical model outputs and per-file archive manifests remain in experiment storage. The Git tag `english-20261115` identifies the original publication.
