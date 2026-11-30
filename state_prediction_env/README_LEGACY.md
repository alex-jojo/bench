# Early P01 benchmark

This guide covers `legacy_P01`, `mechanism.py` and the early builders. Select `data/p01_state_prediction_v1` explicitly. The [current suite](../tasks/state_prediction/board/README.md) uses a different P01 layout and target.

Twenty fixed synthetic learning trajectories support twelve independent next-state questions. The public interface accepts one full-board prediction and leaves answers and rules to the grader.

Build a fresh historical prototype:

```powershell
python -m state_prediction_env.build
python -B -m unittest state_prediction_env.tests.test_shared_environment
python -m state_prediction_env.serve --data output/p01_state_prediction_20261104_v1/data --case T01
```

The default build target is `output/p01_state_prediction_20261104_v1/data`. Choose an unused `--out` directory to rebuild.

Grade predictions offline:

```powershell
python -m state_prediction_env.evaluate --data data/p01_state_prediction_v1 --predictions path/to/predictions.jsonl
```

Supply the question `id` and a nine-bit `next_state`. Duplicate or unknown IDs raise errors. Missing, invalid and inexact boards count as incorrect. Select a fresh `--out` path. Reports are for the evaluator.

Induction uses the public learner pack and layout. A skill-only test uses the frozen skill, current case, layout and instructions. The controller sends those public messages and retains private files, reference predictions and implementation.

The original deployment audit checked 4,608 state/action combinations, 132 historical clicks, twelve questions, public visibility, single submission, invalid and missing predictions, and nine partial rules against an independent coordinate simulator.

## Historical Trace2Skill experiments

The `english_transition_v2` experiment used upstream success analysis on twelve successful records, error analysis on eight failed records and the Combined evolver. All stages shared the goal of learning the three glyph updates. The test received the full frozen skill directory. Use the matching historical runner for the commands below.

```bash
# Run from the repository root
PY=python
"$PY" -m state_prediction_env.run_trace2skill_upstream extract --gpu 8 \
  --out results/p01_trace2skill_upstream_extract_v1
"$PY" -m state_prediction_env.run_trace2skill_upstream test --gpu 8 \
  --extraction results/p01_trace2skill_upstream_extract_v1 \
  --out results/p01_trace2skill_upstream_test30_v1
```

This profile used an 8,192-token extraction budget. `--dry-run` checked the tokenizer without generation.

The earlier P01-specific deployment used the `cll` interpreter and pinned Trace2Skill revision. GPU 8 used 4K extraction and test budgets. GPU 2 supported an 8K extraction budget and 4K tests. Each run required fresh output.

```bash
# Run from the repository root
PY=python

"$PY" -m state_prediction_env.run_trace2skill extract --gpu 2 --scope all \
  --out results/p01_trace2skill_all_extract_v1

"$PY" -m state_prediction_env.run_trace2skill test --gpu 2 \
  --extraction results/p01_trace2skill_all_extract_v1 \
  --out results/p01_trace2skill_all_test30_v1
```

The success-only comparison uses twelve successful records. Both variants used four MAP batches and one REDUCE patch. Each mixed batch used three successes and two failures. Every observed transition remained evidence even when the final submission failed.

Both stages supported `--dry-run`. A complete extraction and its hash were prerequisites for testing. `METRICS.json` grouped single submissions by self-only, right-link and left-link transitions. Requests, raw responses, final output and reasoning were recorded separately.

The historical comparison ran direct, given rules, direct20, one pooled skill, twenty individual skills and Trace2Skill on the same balanced thirty cases. Twenty skills were frozen individually in H01–H20 order. Extraction used 8K (16K for the revised individual condition), tests 4K. Preflight checked ninety fixed test requests and twenty-one extraction requests. The historical deployment recorded `progress.json`, `SUMMARY.md` and complete logs.

The historical recovery tool filled three missing individual skills (H03, H13 and H14) from a 16K-output service, retained the seventeen complete outputs and re-evaluated the same thirty cases with a 4K test budget. Match this deployment to its archived run when reproducing those scores.
