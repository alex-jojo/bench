# Board state prediction

**P01** · [Training histories](../../../storage/datasets/puzzle12_short_v5/P01/public/training/learner_pack.json) · [Held-out cases](../../../storage/datasets/puzzle12_short_v5/P01/public/test/questions.jsonl) · [Protocol](source/puzzle_prompts.py) · [Grader](../../../experiments/skill_experiments/puzzle_adapter.py) · [Native package](source/)

The early P01 and twelve-instance P01–P12 suite share a parameterized transition engine, dataset reader, single-submission protocol and whole-board grader. Each instance has a fixed layout and rule set. Python 3.10+ and the standard library suffice.

Use `storage/datasets/puzzle12_short_v5` for the twelve-instance benchmark. Each instance has twenty different starting boards and twenty different reachable targets. Each trajectory's `initial_observation` supplies its board, goal and budget. Ten attempts reach their goal and ten miss it. Each outcome group contains two trajectories at each length from four to eight clicks. A terminal submission or automatic check adds no click.

Prediction and induction prompts tell the learner to classify the clicked cell by its pre-click value. For each glyph, the author check enumerates all clicked-cell modes, stencils, clip/wrap boundaries and four-bit neighbor tables supported by the engine. The successful trajectories and the failed trajectories each identify exactly one transition function on the public layout. Different encodings that produce identical outputs for every legal input count as one function. Both endpoints of every held-out question are excluded from all training boards and goals across the suite.

Rebuild with `python -B -m state_prediction_env.distinct_histories`. The builder updates the public training histories in the established dataset directory. For the earlier shared-goal histories, check out [the previous revision](https://github.com/alex-jojo/bench/tree/750ab10cdfcde320b2fa0d9a05a4573ef6024528/storage/datasets/puzzle12_short_v5).

## Implementation

`core.py` implements updates using clicked-cell rules, neighborhood scopes, four-bit truth tables and boundary handling. It supports A–I strings and integer states. `instances.py` validates `configs/P01.json`–`P12.json` and the separate `legacy_P01.json`. `dataset.py` separates public and author records. `session.py` validates a single JSON submission. `scoring.py` grades and groups results. `adapter.py` exposes the shared interface, `puzzle_prompts.py` renders prompts, and `serve.py` and `evaluate.py` retain their command-line interfaces. `mechanism.py` supports early P01 diagnostics.

## Selecting P01

The early P01 layout is `g2 g3 g1 / g2 g1 g3 / g3 g2 g1`. The twelve-instance P01 uses a different layout and learning goal. Specify the intended dataset.

For author-side prediction:

```python
from state_prediction_env.instances import PuzzleInstance

legacy = PuzzleInstance.load('legacy_P01')
current = PuzzleInstance.load('P01')
other = PuzzleInstance.load('P02')
after = other.predict('000000000', 'A')
assert legacy.configuration_id == 'legacy_P01'
assert current.configuration_id == 'P01'
```

Use `PuzzleInstance.from_data(data, instance='P02')` to validate the public layout against the selected author configuration. Early data use the legacy mechanism only when rules and layout match. Keep author definitions outside hidden-rule model inputs.

`mechanism.advance()` and the legacy builders preserve early P01 behavior. The old serve/evaluate/session defaults target their historical dataset. Select the twelve-instance data explicitly.

## Suite design

Four neighbor updates combine with three neighborhood patterns:

- P01–P03 flip a neighbor when the clicked cell was 1.
- P04–P06 flip a neighbor unconditionally.
- P07–P09 write a constant 0 or 1.
- P10–P12 write the clicked cell's previous value or its inverse.

The neighborhood pairs are right/left, right/down and (right + down)/(left + up). Combined neighborhoods use two adjacent cells. Glyph layouts, rule roles and training goals vary by instance.

Repaired v4 contains 240 learning trajectories and 144 single-step test questions. Each instance has ten successful attempts, ten genuine budget exhaustions and twelve tests. The shared interfaces discover dataset sizes.

## Run from the repository root

Point `--data` at the suite:

```bash
python -m state_prediction_env --data storage/datasets/puzzle12_short_v5 instances
python -m state_prediction_env --data storage/datasets/puzzle12_short_v5 --instance P02 --case T01 show
python -m state_prediction_env --data storage/datasets/puzzle12_short_v5 --instance P02 --case T01 show --condition given_rules
python -m state_prediction_env --data storage/datasets/puzzle12_short_v5 --instance P02 --case T01 serve
```

With `--condition given_rules`, `show` and `serve` include a top-level `rules` object indexed by glyph. Each entry gives the clicked-cell update, neighbor positions, boundary behavior, four possible neighbor outcomes and an English description of the effect.

The server sends the layout and a question with the board in `before` and the button to click in `action`. Submit one JSON prediction.

```json
{"next_state":"000000000"}
```

The example illustrates the format. One submission ends the case, including an invalid submission. The interface acknowledges recording and termination. The evaluator retains correctness.

`--data` accepts the suite data directory, a containing package or a single-instance directory. Select an instance explicitly for a suite. For early P01:

```bash
python -m state_prediction_env --data storage/datasets/p01_state_prediction_v1 --case T01 serve
```

The original CLI entry points are also available:

```bash
python -m state_prediction_env.serve --data storage/datasets/puzzle12_short_v5 --instance P02 --case T01
python -m state_prediction_env.evaluate --data storage/datasets/puzzle12_short_v5 --instance P02 --predictions predictions.jsonl
```

## Python interface and scoring

```python
from state_prediction_env.session import PredictionSession
from state_prediction_env.scoring import score

session = PredictionSession.load(data, 'T01', instance='P02')
initial = session.initial()
reply = session.submit_text('{"next_state":"000000000"}')
report = score(data, predictions, instance='P02')  # Author-side grading includes the answer key
```

Prediction JSONL contains the question `id` and a nine-bit `next_state`. Full-board equality earns credit. Missing and malformed predictions count as errors. Duplicate or unknown IDs raise an error. Cell accuracy is diagnostic. The original `state_prediction_env.evaluate.score` import remains available.

`adapter.PuzzleAdapter` exposes instances, histories, questions, sessions and rules. `PuzzleEpisode.grade()` reads private answers after the session ends.

## Offline verification

```bash
python -B -m unittest state_prediction_env.tests.test_shared_environment -v
```

Tests use `OFFLINE_ONLY` fixtures. Set `PUZZLE_ENV_TEST_TMPDIR` to choose a writable temporary directory.

Regression checks cover old and new transitions, frozen replays, answers, prompts and scoring. Reproduce historical scores with the matching frozen source and dataset.

The legacy builders cover early P01. Add instance configurations to extend the shared 3×3, two-color, nine-bit protocol. Changing board size requires coordinated protocol and scoring changes.

The [early P01 guide](source/README_LEGACY.md) documents its deployment and experiments.

## Experiment configuration

`experiments/skill_experiments/configs/puzzle.json` selects the short-history twelve-instance dataset, tokenizer, prompt profile, six conditions and output directory. Relative paths resolve against the config file. Use a fresh directory for new experiments. `prepare` checks inputs locally and `run` dispatches model calls.
