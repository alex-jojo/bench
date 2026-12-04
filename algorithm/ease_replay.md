# EASE history replay

`ease_replay` learns one skill per benchmark instance from its public training
trajectories in their published order. For each new trajectory, it asks the
extraction model for up to three complete revisions and replays each against
the observed trajectories in order. The first contradiction stops replay for
that candidate and supplies evidence for repair. An unknown or invalid verdict
blocks acceptance, but replay continues to look for a concrete counterexample.
The current candidate stays in use while it passes all checks. Other compatible
candidates are retained for later rounds.

Proposal and repair requests use a JSON Schema for a batch of zero to three
candidates. The schema defines the fields for executable rules or text skills.
Each decoded candidate is validated separately before replay. The round's
`proposal_issues` records the request phase, error kind, and candidate position
when available. Incomplete generations, format errors, and invalid rules have
separate error kinds. Only candidates admitted to replay receive trajectory verdicts.

When no candidate passes, the model gets one repair pass in the same round.
Feedback includes the candidate, trajectory, observed evidence, and prediction
where available. It distinguishes contradictions, missing coverage, and invalid
verifier responses. Feedback lists the unchecked trajectories when replay stops
early.

If the repair pass leaves every candidate incomplete, the learner checks every
remaining candidate against every trajectory seen so far, reusing cached verdicts.
The candidate with the most supporting trajectories becomes the working draft.
Unknown, invalid, and contradictory verdicts earn zero support. Candidates with
only invalid verdicts cannot become the working draft. Ties favor the incumbent,
then proposal order. The round records each support count and the trajectory count.
When two drafts each support a case the other contradicts, the learner retains
the highest-ranked such alternative and passes both witnesses to the next proposal.
Freezing still requires support on every public training trajectory.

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
