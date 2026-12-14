# Predict Cross v2 + L2 No Replay for one-step state prediction

The writer learns from the 20 public trajectories of one instance at a time.
Successful and unsuccessful trajectories both provide one-step evidence.
The solver receives a frozen skill and submits the complete `next_state`
using the [benchmark's shared protocol](../../tasks/state_prediction/README.md).

| Environment | Instance IDs | L1 target | What the rule must explain |
| --- | --- | --- | --- |
| Board | P01–P12 | `colors` | All nine bits in ABCDEFGHI order after a simultaneous update, accounting for glyph, clicked value and boundaries |
| Tank | TK01–TK12 | `levels` | Four absolute levels in A–D order after the valve comparison and zero floor |
| Queue Editor | Q01–Q12 | `queue` | The six original IDs in order. Q01 uses relative moves or swaps. Q02–Q12 use one-based source positions. |
| Rail Junction | R01–R12 | `tracks` | The complete undirected edge set. List order and endpoint order are immaterial. Duplicate tracks are invalid. |

## Prepare and inspect a plan

Use a fresh run directory. The following commands require no model server.
They project public training records and check the complete 48-instance plan.
The plan counts 12 public questions per instance and does not run a solver.

```sh
python -m pip install -e ".[skillstate]"
python -m algorithm.skillstate.python_replay.prepare_suite runs/state/inputs --family state_prediction
python -m algorithm.skillstate.llm_replay.prepare_event_suite runs/state \
  --family state_prediction --l1-check predict_cross --state-no-replay
python -m unittest algorithm.skillstate.llm_replay.test_state_cross
```

The writer checks the buckets against the installed public histories. For
Rail Junction, the loader relabels the maps and provides the counterfactual
inspection pairs before induction. Specify `--family state_prediction` for
railway IDs because the dependency ledger also uses `R01` through `R12`.

## Generate one skill

The example uses a local Qwen3-8B vLLM writer on port 19210 with a
32,768-token context window and structured JSON output. Set the physical
GPU index and port to match the running server. Use the matching prefix
for the bucket file, including `TK-buckets.json` for Tank.

```sh
python -m algorithm.skillstate.llm_replay.synthesize_event_l2 TK01 \
  --family state_prediction --gpu 0 --port 19210 --workers 4 \
  --buckets runs/state/inputs/state_prediction/TK-buckets.json \
  --output runs/state/TK01 --verify-l1 --l1-check predict_cross \
  --l1-rewrites 3 --no-replay --max-reflections 0
```

1. L1 groups public steps by exact action and observed effect. Each card
   sees complete before and after states. The [task prompts](transition_evidence.py)
   distinguish a reusable update from an observed difference.
2. Blind prediction sees only the skill, `before` and `action` alongside the
   public task context. The internal `prediction` field holds a complete
   state or null. Python compares it with the recorded state. The reviewer
   sees `next_state` for records from other buckets of the same action.
   Goals, budgets and episode outcomes stay out of the evidence.
3. Each card can receive up to three rewrites. Drafts rank by more correct
   predictions, fewer counterexamples, then fewer uncertain reviews. The
   earliest tied draft wins. A card without siblings still receives blind
   prediction checks.
4. L2 compares the selected hypotheses and all observed transitions for
   each action. It publishes the first valid proposal at round zero, with
   no replay or reflection. Board has nine action groups per instance.
   The other environments each have three.

Check `runs/state/TK01/L2/state_prediction/TK01/manifest.json` for
`status: completed`, `replay: false`, L1 algorithm
`l1_bucket_prediction_cross_v2`, the target above and `selected_round: 0`
for every action. Inspect the L1 `unresolved` list separately. These checks
measure training coverage and do not estimate held-out accuracy.

## Evaluate a frozen skill

Use the shared evaluator with a separate solver and matching tokenizer.
Keep the benchmark's native one-step question and answer format.

```sh
python -m skill_experiments eval state_prediction TK01 skill_state \
  --skill-file runs/state/TK01/L2/state_prediction/TK01/SKILL.md \
  --base-url http://127.0.0.1:19211/v1 --model Qwen3-4B \
  --tokenizer /path/to/Qwen3-4B --feedback hidden --test-tokens 8192 \
  --out runs/state/TK01-eval
```
