# Skill induction algorithms

- [EASE history replay](ease_replay.md)

## SkillState

`skill_state` learns one skill per benchmark instance from public training trajectories in their published order. The learner stores observed evidence, competing rules, and the selected draft. Each round can export a provisional `SKILL.md`, including when the current draft has unresolved evidence.

Candidate generation uses the native Qwen baseline system prompt verbatim. A proposal with one trajectory uses the `qwen_twenty` prompt. A proposal with multiple trajectories uses the `qwen_one` prompt. The user message supplies the evidence selected for the proposal, prior feedback, and the structured output instructions.

Replay uses a separate model prompt to compare a rule or draft with observed results. It records a prediction, an observation ID, and a verdict of support, conflict, or unknown. When a draft leaves evidence unresolved or a decision loses every competing explanation, the learner can request a complete replacement and replay it against the observed history. Model judgments can miss counterexamples. Held-out scores measure the performance of the resulting skill separately.

### Run extraction

Install the benchmark from the repository root with `python -m pip install -e .`. The extraction config supplies the model endpoint, tokenizer, and generation settings. Use a fresh output directory for each run.

```sh
python -m skill_experiments.family_skills boolean MX01 extract --method skill_state --config run-config.json --out runs/skill-state/MX01
```

The same command accepts `multi_select GB01`, `dependency W01`, and `state_prediction P01`. The default protocol for GB, PR, MR, and OL is interactive.

Each round records its draft and state in `rounds/NN/`. The output root contains the final `SKILL.md` and `FROZEN.json`, which records the file hash, training verdict counts, and unchecked trajectories.

### Score a frozen skill

Set the evaluation endpoint and served model with the shared evaluator options or environment variables.

```sh
python -m skill_experiments eval boolean MX01 skill_state --skill-file runs/skill-state/MX01/SKILL.md --out runs/skill-state/MX01/eval
```

### Run the offline tests

```sh
python -m unittest algorithm.test_skill_state
```
