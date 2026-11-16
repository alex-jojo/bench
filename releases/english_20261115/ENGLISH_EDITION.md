# English benchmark edition

From the cloned repository, use `cd current` for the six English environments. This directory contains their task fixtures, scoring rules, training histories and model-facing prompts. The repository root also contains the extended order-checkout runners and the code-review routing pilot.

| Environment | Inputs or entry point |
|---|---|
| Email priority, MX01–MX12 | `skill_experiments/configs/mail_mixed.json` |
| Board transitions, P01–P12 | `skill_experiments/configs/puzzle.json` |
| Supplier review, PR01–PR12 | `skill_experiments/configs/pr01_af_twelve.example.json` |
| Business lookup, BR01 | `skill_experiments/configs/br01.json` |
| Workflow, W01–W12 | `workflow_dependency_env/` and the version-matched `workshop_suite12_gpu6_20261109_v1/data` |
| Checkout promotions, OD01–OD12 | `order_checkout_env/` and `python -m order_checkout_env.run_direct --help` |

The historical single-instance supplier benchmark uses `skill_experiments/configs/pr01.json`. The separate eight-check X/Y experiment has its own `pr01_xy_english/config.json` and `pr01_xy_english/runtime`. The business lookup variants are in `data/br01_clean12_en` and `data/br01_binding12_en`. The early P01 fixtures retain their three original dataset names under `data/`. Their public inputs are English.

The edition-local Workflow dataset for the versioned benchmark uses the original W12 mechanism. Its matching execution adapter is in `workshop_suite12_gpu6_20261109_v1/runtime`. The current W12 mechanism and its validation remain in `workflow_dependency_env/`.

The archive at `/media/chenzhipeng/cll/bench_chinese_archive_20261115` contains the source text and per-file SHA-256 manifests. Historical model calls and scores stay under the original benchmark root. English derivatives of frozen mail skills and Workflow references have separate source records. Start a new output directory for a language comparison.

From this edition's root, run the following commands to inspect a question and repeat the offline language checks.

```sh
python -B -m order_checkout_env show --instance OD01 --case Q01 --condition direct
python -B -m state_prediction_env --data data/puzzle12_repaired_v4 --instance P01 --case T01 show
python -B verification/verify_release.py --fixtures-only --out /tmp/bench-english-environments.json
python -B verification/verify_isolation.py --fixtures-only --out /tmp/bench-english-isolation.json
```

For new native SkillPyramid runs, use this edition's `skillpyramid_prompt_split_20261114_161919/run.py` with a fresh output directory. Its public input snapshot and seed hashes are checked before inference. BGE, Merge20 and native SkillPyramid read their non-mail seeds from `storage/skill_pyramid/english_seeds_v1/`. Mail uses `storage/skill_pyramid/mail_core12_english_v1/`. Use the local English sources for future data and prompt updates. The Chinese archive and original dated jobs are for historical reference only.

To replay frozen baselines, copy those two seed directories from the server into this edition, then run `python -B skillpyramid_prompt_split_20261114_161919/check_creation.py`. Omitting `--fixtures-only` from the environment check also verifies the frozen mail skills. Model weights and endpoint settings are supplied locally. For native GPU runs, use `--gpu` for the physical index and set `CUDA_VISIBLE_DEVICES` to the corresponding UUID.
