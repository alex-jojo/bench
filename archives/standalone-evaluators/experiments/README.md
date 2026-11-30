# Reproduce the four-family evaluations

Both protocols cover 12 instances each of gift packing, supplier review, meeting rooms and onboarding letters. Each instance has 20 training histories and 12 test questions. The selection runner grades one selected set per question. The four-system runner executes the original multi-turn tools. They use separate system prompts, graders and output directories.

Run from the repository root with Python 3.10 or later. Use the published environment datasets in this checkout. For model evaluation, install the [Qwen runtime](qwen3_runtime/ENVIRONMENT.md), place the matching tokenizer at `storage/models/Qwen3-4B`, and start Qwen3-4B vLLM completion endpoints on localhost ports 18820–18822 with a 32768-token context. The runners use the Qwen chat template with thinking enabled. Native methods also require both pinned Git submodules and their Python dependencies.

## Single-response selection

```sh
python -B experiments/selection/experiment.py GB01 baseline
python -B experiments/selection/selection_baselines.py
python -B experiments/selection/progress.py
```

The paired suite covers 576 questions under each of direct and given-rules conditions. For family-wide induction and evaluation, use `lanes.py work qwen GB`. Run Qwen induction before `skillpyramid_offline`, which reuses its twenty single-history seeds. The other native method is `trace2skill`. Use the optional `prefetch_skills.py` worker to prepare training skills ahead of an existing Qwen run.

## Multi-turn tool use

```sh
python -B experiments/four_systems/experiment.py GB01 baseline
python -B experiments/four_systems/experiment.py GB01 direct20
python -B experiments/four_systems/lanes.py work qwen GB
python -B experiments/four_systems/lanes.py work skillpyramid_offline GB
```

By default each protocol stores calls, scores and progress below `results/selection/` or `results/four_systems/`. Set `BENCH_RUN_DIR` to a distinct absolute directory for a new run. Reuse it only with the same protocol, model, settings and inputs. The Linux family launchers accept `launch` to start background workers.

In multi-turn evaluation, each reply contains one JSON tool call, followed by the environment's observation. Each evaluation turn has an 8,192-token generation limit. Use `given_rules` in place of `baseline` to run just the explicit-rule condition for any instance.

Gift-box action generation uses a Qwen3 vLLM completions endpoint with token ID returns, the `qwen3` reasoning parser and structured output choices. Each turn uses up to 8,192 tokens for reasoning and one action combined. The runner uses two concurrent evaluations per endpoint. Use a dedicated endpoint for GB. The following command runs all 144 Given rules cases on one endpoint from the repository root.

```sh
export BENCH_RUN_DIR="$PWD/results/gb-constrained-given-rules"
for number in $(seq -w 1 12); do
  python -B experiments/four_systems/experiment.py "GB$number" given_rules --port 18820 || exit
done
```

The optional `direct20` condition includes the instance's twenty public trajectories and its step-reward guide. Both evaluation protocols accept this mode. The same guide accompanies recorded actions during skill induction and trace analysis. SkillRefiner's trace spans carry the guide and step rewards, while its binary grouping uses the final outcome. For a new reward-aware run, use a fresh output directory and regenerate individual skills before merging, selecting five or building an offline pyramid.

For GB, PR, MR and OL tool episodes, the grader records an integer `reward` for the current action and cumulative `points` beside the public `event` in each test trajectory. Only the public event goes into subsequent model messages. Training and testing use the same credit rules. Each required item, applicable inspection, initially incorrect switch or required section earns at most one point. For a letter section, the first appended copy must have all the correct fields. Submission earns zero. The case result records `process_points`, `max_process_points` and `process_rate` alongside the terminal grade. A room that starts fully correct has zero available points and a null rate.

Runs on a host with only public fixtures record `process_scoring: pending_answer_key` when grading is deferred. To score a completed trajectory on the author host, run the following command with its matching instance and case. It replays the saved actions, verifies each observation, adds scores to the trajectory atomically, and prints the case totals. It accepts both interactive `episode.json` and paired-run case JSONL. Repeating the command verifies existing scores.

```sh
python -B -m experiments.process_rewards GB01 Q01 path/to/episode.json
```

## Gift-only native pair

With the model server already running, supply its port and a fresh output directory.

```sh
python -B experiments/gift_methods/run_pair.py --port 18820 --data tasks/multi_select/gift-box/source/data --output results/gift-native --trace Trace2Skill --pyramid skill_pyramid --weights storage/models/Qwen3-4B
```
