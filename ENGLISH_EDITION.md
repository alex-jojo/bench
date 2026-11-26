# English benchmark datasets

The [root environment index](README.md) lists the maintained tasks. Run commands from the root of this checkout.

## Boolean rule classification

The [family guide](bool/README.md) groups the balanced MX, OD, CO and HT datasets and documents their native prompt and submission formats.

| Dataset | Primary entry point |
| --- | --- |
| Email | `skill_experiments/configs/mail_mixed.json` |
| Checkout | `order_checkout_env/` |
| Code review | [Balanced](code_review_routing_pilot/data12_balanced/) and [mixed](code_review_routing_pilot/data12_mixed/) datasets |
| Hotel booking | [English test questions](hotel_booking_env/public/en/Questions.md) and [scoring instructions](hotel_booking_env/README.md) |

## Multi-select rule learning

The [multi-select guide](multi_select/README.md) lists the four datasets, the shared single-response evaluator and paired baseline results for all 576 cases. Each instance provides 20 historical trajectories and 12 held-out profiles.

## Dependency environments

| Dataset | Primary entry point | Evaluation data |
| --- | --- | --- |
| Workshop processing (W01–W12) | [Workshop guide](workflow_dependency_env/README.md) | [Version-matched workshop dataset](workshop_suite12_gpu6_20261109_v1/data/) |
| Grouped ledger report preparation (R01–R12) | [Report preparation guide](report_refresh_env/README.md) | [Grouped ledger v10 work orders](report_refresh_env/data/grouped/evaluation/WORK_ORDERS.json) |
| Component upgrade (CU01) | [Branched installation](component_upgrade_env/README.md) | [v3 fixtures](component_upgrade_env/data/fixtures_v3) |
| Export-only component upgrade (CU01S) | [Single-chain installation](component_upgrade_single_env/README.md) | [v6 fixtures](component_upgrade_single_env/data/fixtures_v6) |

The versioned workshop dataset uses the original W12 mechanism and the [matching driver](workshop_suite12_gpu6_20261109_v1/runtime/). The revised W12 definition and its tests live in `workflow_dependency_env/`. Pair the dataset with its matching backend.

## Other environments

| Dataset | Primary entry point |
| --- | --- |
| Board transitions | `skill_experiments/configs/puzzle.json` |


## Additional English datasets

The single-organization supplier benchmark uses `skill_experiments/configs/pr01.json`. The eight-check X/Y experiment has its own `pr01_xy_english/config.json` and runtime. The three early P01 datasets retain their original names under `data/`.

## Frozen skills and verification

For new shared-rule comparisons, generate fresh Qwen leaves and build SkillPyramid with the [baseline comparison runners](experiments/BASELINES.md). The snapshot runner below reuses hash-locked historical leaves. Its build, per-question creation and answer requests use the current public rules.

For native runs with the published leaves, use `skillpyramid_prompt_split_20261114_161919/run.py` with a fresh output directory. The runner checks the public input snapshot and seed hashes before inference. To replay the published baselines, supply the server's `storage/skill_pyramid/mail_core12_english_v1/` and `storage/skill_pyramid/english_seeds_v1/` at those paths. Then run:

```sh
python -B skillpyramid_prompt_split_20261114_161919/check_creation.py
python -B verification/verify_release.py --out results/english-with-seeds.json
```

Use `--fixtures-only` to check the distributed tasks without the external mail skills. Model runs also require local weights and endpoint settings. For native GPU runs, use the physical index for `--gpu` and the corresponding UUID for `CUDA_VISIBLE_DEVICES`. Historical model outputs and per-file archive manifests remain in experiment storage. The Git tag `english-20261115` identifies the original publication.
