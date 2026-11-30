# Email priority

**MX01** · [Training histories](../../../storage/balanced_mail_order_en_v1/mail/instances/MX01/training20/trajectories.jsonl) · [Held-out cases](../../../storage/balanced_mail_order_en_v1/mail/instances/MX01/test12/public/questions.jsonl) · [Protocol](../../../experiments/skill_experiments/bool_protocol.py) · [Grader](../../../experiments/skill_experiments/adapters.py) · [Native package](source/)

The balanced mail evaluator reads the question's initial observation and grades a single priority label.

Each of MX01–MX12 has its own priority policy, 20 synthetic historical submissions (ten correct) and 12 held-out emails. Classify one full email per session. The balanced evaluation takes one response such as `{"label":"P2"}`. Use `messages --condition direct20` to see the evaluation prompt for an instance and case. The `serve` command exposes the historical tool API. Public feedback contains `label_correct` and `task_success`. The grader reads `test12/author/answer_key.json`.

## Run

Run from the repository root. `mail_mixed.json` is the suite configuration and `mail.json` is an alias. `prepare` and `check` work without an inference service.

```bash
python -B -m email_classification_env instances
python -B -m email_classification_env --instance MX01 --case Q01 show
python -B -m skill_experiments prepare --config experiments/skill_experiments/configs/mail_mixed.json --out results/mail_prepare_NEW
python -B tasks/boolean/email-priority/source/one_step_mail.py prepare --out results/direct_NEW
python -B tasks/boolean/email-priority/source/run_mail_success_skill.py prepare --out results/trace2skill_NEW
python -B tasks/boolean/email-priority/source/one_step_mail.py prepare --minimal-direct --out results/direct_minimal_NEW
python -B -m skill_experiments.qwen_merge20 mail_mixed --offline-check
python -B -m offline_skill_pyramid.mail check
python -B -m offline_skill_pyramid.mail check --seeds optimizer
```

The shared default conditions are `direct`, `given_rules`, `direct20`, `qwen_one`, `qwen_twenty` and `trace2skill`. Select a subset with `--conditions`. Standard direct includes the public structure. `--minimal-direct` uses a shorter policy-family description in the balanced prompt. Older suites retain their historical minimal format. The dedicated one-step and Trace2Skill scripts select direct and mixed-feedback Trace2Skill respectively.

### Qwen Merge20 and SkillPyramid

Merge20 summarizes the instance's twenty single-record skills in one call and uses the resulting skill on all twelve tests. SkillPyramid builds one frozen pyramid per instance and uses native two-stage `skill_create` per question. With `--seeds optimizer`, SkillOptimizer creates success or failure skills from the original twenty records before the same build and evaluation. The standalone pyramid runner defaults to optimizer seeds.

The English suite preserves IDs, six Boolean facts, grading and feedback. The default Qwen20, BGE and Merge20 seeds live in `storage/skill_pyramid/mail_core12_english_v1/prepared`. Twenty-eight seed quotations were translated and 212 seed bodies were preserved byte for byte. `ENGLISH_EDITION.json` records source and derivative hashes. The original responses and seeds remain in experiment storage.

After completing a fresh English Qwen20 run, import its outputs into a new directory. The importer checks the training bytes, raw responses and frozen records.

```bash
python -B -m offline_skill_pyramid.mail prepare-seeds --source-run results/ENGLISH_QWEN20_RUN --prepared storage/skill_pyramid/mail_qwen20_new/prepared
```

For model evaluation, copy `mail_mixed.json` beside the original and set `base_url`, `gpu_index` and `gpu_uuid` for test and extraction. The shared pipeline and pyramid accept `--config`. Merge20 accepts a single-endpoint `--endpoint-config`. Use new result directories.

```bash
python -B -m skill_experiments run --config experiments/skill_experiments/configs/mail.local.json --out results/mail_run_NEW
python -B -m skill_experiments.qwen_merge20 mail_mixed --endpoint-config endpoint.local.json
python -B -m offline_skill_pyramid.mail run --config experiments/skill_experiments/configs/mail.local.json --out results/pyramid_NEW
```

## Historical data

The experiment server stores M01-DANY, Boolean12, the 360-question MX suite and earlier sources under `storage/archives/mail_before_core12_20261112_mAjPwB/`. `CONTENTS.json` records provenance and `SHA256SUMS` verifies the archives. Frozen skills, earlier model outputs and their matching deployments remain available there.
