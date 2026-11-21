# Reproduce the four-family evaluations

Both protocols cover 12 instances each of gift packing, supplier review, meeting rooms and onboarding letters. Each instance has 20 training histories and 12 test questions. The selection runner grades one selected set per question. The four-system runner executes the original multi-turn tools. They use separate system prompts, graders and output directories.

Run from the repository root with Python 3.10 or later. Use the published environment datasets in this checkout. For model evaluation, install the [Qwen runtime](../qwen3_runtime/ENVIRONMENT.md), place the matching tokenizer at `storage/models/Qwen3-4B`, and start Qwen3-4B vLLM completion endpoints on localhost ports 18820–18822 with a 32768-token context. The runners use the Qwen chat template with thinking enabled. Native methods also require both pinned Git submodules and their Python dependencies.

## Single-response selection

```sh
python -B experiments/selection/experiment.py GB01 baseline
python -B experiments/selection/selection_baselines.py
python -B experiments/selection/progress.py
```

The paired suite covers 576 questions under each of direct and given-rules conditions. For family-wide induction and evaluation, use `lanes.py work qwen GB`. Run Qwen induction before `skillpyramid_offline`, which reuses its twenty single-history seeds. The other native method is `trace2skill`. The optional prefetch and tail workers accelerate an existing run.

## Multi-turn tool use

```sh
python -B experiments/four_systems/experiment.py GB01 baseline
python -B experiments/four_systems/lanes.py work qwen GB
python -B experiments/four_systems/lanes.py work skillpyramid_offline GB
```

By default each protocol stores calls, scores and progress below `results/selection/` or `results/four_systems/`. Set `BENCH_RUN_DIR` to a distinct absolute directory for a new run. Reuse it only with the same protocol, model, settings and inputs. The Linux family launchers accept `launch` to start background workers.

The optional Linux maintenance script `four_systems/roll_batch.py DEPLOYMENT` performs a rolling restart of three matching live vLLM servers to change their batch limit from 4 to 16. It needs the deployment's bridge.py, gpu0–gpu2 endpoint.json and service.json manifests, and matching live worker processes. Ordinary evaluation can use three already-configured endpoints.

## Gift-only native pair

With the model server already running, supply its port and a fresh output directory.

```sh
python -B experiments/gift_methods/run_pair.py --port 18820 --data gift_box_env/data --output results/gift-native --trace Trace2Skill --pyramid skill_pyramid --weights storage/models/Qwen3-4B
```
