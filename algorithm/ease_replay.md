# EASE history replay

`ease_replay` learns one skill per benchmark instance from its public training
trajectories in their published order. For each new trajectory, it asks the
extraction model for up to three complete revisions and replays each against
the observed trajectories in order. The first contradiction stops replay for
that candidate and supplies evidence for repair. An unknown or invalid verdict
blocks acceptance, but replay continues to look for a concrete counterexample.
The current candidate stays in use while it passes all checks. Other compatible
candidates are retained for later rounds.

When no candidate passes, the model gets one repair pass in the same round.
Feedback includes the candidate, trajectory, observed evidence, and prediction
where available. It distinguishes contradictions, missing coverage, and invalid
verifier responses. Feedback lists the unchecked trajectories when replay stops
early.

If the repair pass still leaves every candidate incomplete, the learner chooses
a working draft for the next proposal. It targets the incumbent's first recorded
contradiction, or its first unknown verdict when there is no contradiction. A
challenger must pass that case and preserve every previously observed success of
the incumbent. When early stopping left the incumbent unchecked on a challenger's
known failure, the learner checks that case on the incumbent as well. These
targeted comparisons reuse cached verdicts. Other unchecked cases stay unchecked.

The first revision meeting those conditions becomes the next working draft.
If two drafts each explain a case the other contradicts, the learner keeps
the incumbent and one competing draft, and sends both witnesses to the next
proposal. On first use, the first candidate with a valid verdict supplies the
comparison base. A draft can guide revision while it still has unresolved cases.

- Boolean and multi-select candidates use executable rules. The same rule
  object produces the predictions and the final English `SKILL.md`.
- Dependency and state prediction candidates use natural-language rules. A
  model verifier cites numbered observations from the recorded trajectory.
  An unknown or invalid verdict blocks acceptance.

## Run extraction

Install the benchmark from the repository root with `python -m pip install -e .`.
Use the benchmark's existing extraction configuration for the model endpoint
and tokenizer. GB, PR, MR, and OL use the interactive protocol by default.

```sh
python -m skill_experiments.family_skills boolean MX01 extract --method ease_replay --config run-config.json --out runs/ease/MX01/skill
```

The same command accepts `multi_select GB01`, `dependency W01`, and
`state_prediction P01`. Each run uses a fresh output directory. `rounds/`
records candidate rules, verdicts, and repair feedback. `chosen` identifies a
full-prefix winner, while `working_draft` identifies the base for the next round.
`FROZEN.json` and
`SKILL.md` are saved when a candidate passes all public training checks.
An unsuccessful run records the working draft and remaining verdicts in
`INCOMPLETE_SKILLS.json`.

## Score a frozen skill

Use the shared evaluator for held-out scoring. Extraction checks consistency
with the public training observations. Held-out scoring measures how the
executor uses the resulting skill on new cases.

```sh
python -m skill_experiments eval boolean MX01 ease_replay --skill-file runs/ease/MX01/skill/SKILL.md --out runs/ease/MX01/eval
```

## Test

```sh
python -m unittest algorithm.test_ease_replay
```
