# Workflow dependencies

**W01** · [Training histories](../../../storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data/public/instances/W01/TRAINING20.jsonl) · [Held-out cases](../../../storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data/evaluation/W01/QUESTIONS_12.json) · [Protocol](editions/workshop_suite12_gpu6_20261109_v1/runtime/suite_adapter.py) · [Grader](editions/workshop_suite12_gpu6_20261109_v1/runtime/workshop.py) · [Native package](source/)

The released suite pairs its data with the [version-matched backend](editions/workshop_suite12_gpu6_20261109_v1/runtime/). [Revised W12](../trajectories/README.md) has its own training archive and acceptance rules.

See the [runner-native training logs and test verification](../trajectories/README.md) for the scripted CPU trajectories.

W01–W12 are twelve manufacturing environments. Each has independent training and test episodes and a fixed dependency graph.

`core.py` defines actions, workpiece state, AND prerequisites, irreversible scrap, public feedback and grading. `configs/W01.json` through `W12.json` define twelve different dependency graphs with paired acceptance criteria. `instances.py` validates the configuration. `adapter.py` binds explicitly selected, version-matched data. `runner.py` separates induction and execution, logs steps and replays them offline. `trace2skill.py` adapts the shared extractor and pinned Combined evolver. The CLI and `runtime_guard.py` check inputs, service identity and physical GPU before serial dispatch. Tests cover state, grading, feedback isolation, budget and evidence integrity.

In the revised mechanisms, G needs F in W11 and both B and F in W12. Both accept G for target V. The eight actions are body preparation, forming, connector activation, connector shaping, assembly, calibration, commissioning and packaging (A–H).

Run a standalone episode without training data or a GPU:

```python
from workflow_dependency_env import Episode, load_mechanism, make_task, command
import json

config = load_mechanism("W12")
task = make_task("W12", "example", list("CDF"), "local:G", "manual")
episode = Episode(config, task)
for node in "ABGS":
    result = episode.step(json.dumps(command(node, task["work_order_id"], "local:G")))
    feedback = result["observation"]
print(episode.grade())
```

Give the model `episode.messages()` and each `result["observation"]`. The evaluator retains the configuration, private diagnostics and grade. Repeated processing or an unmet prerequisite scraps the workpiece. Independent steps can occur in any valid order. Each case starts fresh.

The execution prompt follows the grouped-ledger work-order format. The user message names the target in `required_output` and describes each tool under its name in `tools`. Processing tools list their output in `produces`. The `given_rules` condition adds the instance's `processing` and `product_acceptance` rules in `reference_context`. A learned skill uses the same field with kind `skill`. Skill induction pairs the workshop's public tool descriptions and common instructions with the recorded training trajectories.

Run the environment checks:

```bash
python -B -m unittest discover -s tasks/dependency/workshop/source/tests -v
```

The environment tests use the Python standard library. Trace2Skill integration needs the pinned clean submodule and `experiments/skill_experiments/requirements-trace-adapter.txt`. Model evaluation also needs the local tokenizer and inference service.

## Evaluate the released workshop suite

Run held-out cases with the shared evaluator. Set `OPENAI_COMPATIBLE_BASE_URL` to the model API root ending in `/v1`.

```sh
python -m skill_experiments eval dependency W01 direct --out runs/w01/direct
```

The shared suite selects the released W12 mechanism and its matching trajectories. Historical experiments are recorded below.

### Qwen3-4B report-format baseline

The paired evaluation used the released W01–W12 mechanisms, including the original W12, with the `workshop_report_format_v2` prompt for all twelve instances. Each condition ran the same 144 work orders. All 288 trajectories passed replay verification.

| Condition | Successful work orders | Successful with the fewest calls |
|---|---:|---:|
| `none` | 6/144 | 4/144 |
| `given_rules` | 124/144 | 100/144 |

Incomplete induction and overlong frozen skills skip that condition for the instance. Reports show skips alongside accuracy on executed tests. Network errors, input changes and runtime context overruns preserve the first response and halt dispatch. Every new run uses its own output directory.

The output includes requests and first responses in `calls/`, `CALL_LEDGER.json`, per-case `STEPS.json` and `RESULT.json`, aggregate results and `progress.json`. Completion requires replay and hash checks before writing `AUDIT.json` and `evidence.zip`. The standalone audit uses the original configuration and matching data and source.
