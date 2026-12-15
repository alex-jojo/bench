# Running benchmark evaluations

Use one held-out evaluator for all four families and all ten comparison conditions.

```sh
python -m skill_experiments eval boolean MX01 direct --out runs/mx01/direct
python -m skill_experiments eval state_prediction Q01 given_rules --out runs/queue01/rules
python -m skill_experiments eval dependency W01 direct20 --out runs/w01/direct20
```

Set `OPENAI_COMPATIBLE_BASE_URL` to the model API root ending in `/v1`. For a frozen instance skill, pass `--skill-file SKILL.md`. Retrieval and SkillPyramid take `--case-skills DIRECTORY`. Use a fresh output directory on each invocation. The [baseline guide](../baselines/README.md) covers method inputs. The [runtime guide](qwen3_runtime/ENVIRONMENT.md) describes serving Qwen.

## Multi-turn tool use

GB, PR, MR and OL use interactive episodes with hidden step rewards by default. All Qwen3-4B methods use [legal-action decoding](../tasks/multi_select/suite/README.md#interactive-test-trajectories) for interactive runs. Pass the matching local tokenizer with `--tokenizer` or place it under `storage/models/Qwen3-4B`. Select the single-response protocol explicitly when an experiment requires it.

```sh
python -m skill_experiments eval multi_select PR01 direct --case Q01 --out runs/pr01/interactive
python -m skill_experiments eval multi_select PR01 direct --protocol selection --case Q01 --out runs/pr01/selection
```

The evaluator writes `metrics.json` and `cases/<case>/episode.json`. Interactive runs also save the native trajectory and step rewards under `native/<method>/cases/<case>/`. See the [evaluation guide](../evaluation/README.md) for replay and the [archive](../archives/standalone-evaluators/README.md) for the previous standalone entry points.

To build a multi-select Trace2Skill artifact, use the method's training adapter and then pass its frozen skill to the shared evaluator. Select the same protocol in both commands.

```sh
python -m skill_experiments.family_skills multi_select MR01 extract --method trace2skill --config local.json --out runs/mr01/skill
python -m skill_experiments eval multi_select MR01 trace2skill --skill-file runs/mr01/skill/SKILL.md --out runs/mr01/eval
```
