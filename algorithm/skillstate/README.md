# SkillState Predict Cross v2 + L2 No Replay

For Board, Tank, Queue Editor and Rail Junction, see the
[one-step state prediction guide](STATE_PREDICTION.md).

## Dependency tasks

This writer learns an action policy from the 20 public training trajectories
of a single dependency instance. It supports component upgrade (`CU`),
floor plan (`FP`), grouped ledger (`R`) and workshop (`W`), IDs 01 through 12.
Use `--family dependency` to distinguish ledger IDs from railway IDs.

## Run the writer

From the repository root, install the package and prepare all four dependency
environments. This step runs on the CPU. It groups public actions by observed
effect and event, checks training coverage, and separates protocol steps.

```sh
python -m pip install -e ".[skillstate]"
python -m algorithm.skillstate.python_replay.prepare_suite runs/cross/inputs --family dependency
```

Use a local vLLM server with the served model name `Qwen3-8B`, a 32,768-token
context window, thinking enabled and support for structured JSON output.
The example assumes physical GPU 0, port 19210 and an available `nvidia-smi`.
Choose a fresh output directory when changing inputs or verification settings.

```sh
python -m algorithm.skillstate.llm_replay.synthesize_event_l2 CU02 \
  --family dependency --gpu 0 --port 19210 --workers 4 \
  --buckets runs/cross/inputs/dependency/CU-buckets.json \
  --output runs/cross/CU02 --verify-l1 --l1-check predict_cross \
  --l1-rewrites 3 --no-replay --max-reflections 0
```

For a different instance, change the instance ID, bucket file prefix and
output directory together. For example, `R01` uses `R-buckets.json`.

During L1 verification, predictions, cross-bucket checks and rewrites share
the writer's `--workers` request limit. Records from a single card can use
all four slots. The writer collects responses in input order and waits for
the card's full round before rewriting it. Cached responses keep their
original record paths. With one writer per GPU, seven GPUs running four
requests each allow up to 28 concurrent requests.

## How the two stages work

1. The writer produces an L1 observation card for each action and effect
   bucket. The dependency prompt distinguishes the available inventory,
   the requested product, the immediate operation status and final task success.
2. Predict Cross v2 tests each card on its own records. It supplies the
   pre-action state and action and withholds the recorded operation status.
   It also checks records in other buckets of the same action for
   counterexamples. The model can revise each card up to three times.
   Drafts rank by correct in-bucket predictions, then by fewer counterexamples
   and fewer uncertain reviews. Ties keep the earlier draft. The manifest
   records any unresolved cards.
3. L2 groups the selected cards and their training evidence by action.
   `--no-replay` publishes each group's first valid proposal at round 0.
   The L1 checks still run. The writer skips L2 replay and reflection.

The dependency proposal protocol v2 reserves bucket IDs for
`supporting_buckets`. If a condition uses a training identifier, the
next request can edit only the flagged `when` fields. Each response is
checked again within the existing three attempts for round 0. A repair
cannot change an effect, the action, the evidence list or an unrelated
condition. Branches with identical `when` and `effect` text after trimming
outer whitespace share one branch with all citations in first-seen order.
Different effects under one condition still fail validation. Use a fresh
output directory for the new version.

## Outputs and evaluation

Paths below are relative to `runs/cross/CU02`.

| File | Contents |
| --- | --- |
| `L1/dependency/CU02/skills.json` | Original cards before verification |
| `L1-verified/dependency/CU02/skills.json` | Selected cards after verification |
| `L2/dependency/CU02/L1_LIBRARY.md` | Selected L1 cards rendered as Markdown |
| `L2/dependency/CU02/SKILL.md` | Assembled first-proposal L2 policy |
| `L2/dependency/CU02/manifest.json` | L1 checks, rewrite counts, unresolved cards and L2 selections |

Check the manifest for `status: completed`, L1 algorithm
`l1_bucket_prediction_cross_v2`, prediction target `operation_status`,
`replay: false` and `selected_round: 0` in every L2 selection.
Use the frozen policy with the shared evaluator. The example assumes a
separate Qwen3-4B solver on port 19211 and a matching local tokenizer.

```sh
python -m skill_experiments eval dependency CU02 skill_state \
  --skill-file runs/cross/CU02/L2/dependency/CU02/SKILL.md \
  --base-url http://127.0.0.1:19211/v1 --model Qwen3-4B \
  --tokenizer /path/to/Qwen3-4B --feedback hidden --test-tokens 8192 \
  --out runs/cross/CU02-eval
```

## Offline checks

These tests exercise dependency and state prediction prompts, ordered
feedback, the shared request limit, cache reuse and round-zero publication.
They use scripted model responses and require no inference server.

```sh
python -m unittest algorithm.skillstate.llm_replay.test_dependency_cross \
  algorithm.skillstate.llm_replay.test_state_cross \
  algorithm.skillstate.llm_replay.test_l1_concurrency
```
