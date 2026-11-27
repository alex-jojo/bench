# Bench

Run the English benchmarks from the repository root with Python 3.10 or later. Each environment has its own task data, public model interface and scoring code. Use English for new questions, prompts, options, training histories, policies, answer keys and documentation.

## [Boolean rule classification (`bool`)](bool/README.md)

Each case gives one complete observation. Six Boolean facts and the instance's ordered rules determine which of four labels to submit.

| Environment | Instances | Task |
| --- | --- | --- |
| [Email priority](email_classification_env/README.md) | MX01–MX12 | Classify a complete email under the instance's priority policy. |
| [Checkout promotions](order_checkout_env/README.md) | OD01–OD12 | Select the promotion that applies to a store order. |
| [Code review routing](code_review_routing_pilot/README.md) | CO01–CO12 | Route a single changed file to its owning team. |
| [Hotel booking](hotel_booking_env/README.md) | HT01–HT12 | Select a contract hotel for a business trip. |

## [Multi-select rule learning](multi_select/README.md)

Each English work order describes five profile attributes and lists the candidates. In the interactive protocol the model completes the order using the environment's tools. The single-response protocol asks for all applicable IDs in one JSON response and scores an exact set match. See the [answer format](multi_select/answer_format.txt).

| Environment | Instances | Select |
| --- | --- | --- |
| [Gift-box packing](multi_select/GB/system.txt) | GB01–GB12 | Items that belong in the box |
| [Supplier review](multi_select/PR/system.txt) | PR01–PR12 | Checks that apply to the supplier |
| [Meeting-room setup](multi_select/MR/system.txt) | MR01–MR12 | Devices that should be on |
| [Onboarding letters](multi_select/OL/system.txt) | OL01–OL12 | Sections that belong in the letter |

## Dependency environments

Each instance has a fixed dependency graph. The agent must complete the prerequisites for the requested output before submitting it.

| Environment | Instances | Task |
| --- | --- | --- |
| [Workshop processing](workflow_dependency_env/README.md) | W01–W12 | Process a workpiece in a valid order and submit it for acceptance. |
| [Grouped ledger report preparation](report_refresh_env/README.md) | R01–R12 | Process a supplier ledger and publish the requested report. |
| [Component upgrade](component_upgrade_env/README.md) | CU01–CU12 | Install the requested typesetting components across twelve supplier dependency graphs. |
| [Floor plan](floor_plan_env/README.md) | FP01–FP12 | Process drawing fragments and deliver the requested floor, wall, door, or complete model. |

The [CU01S export-only component upgrade](component_upgrade_single_env/README.md) is listed separately as an additional variant.

## One-step state prediction

Each test question gives the current state in `before` and one move in `action`. Submit one JSON object with the single field `next_state`. A question earns one point when the response has the required format and the complete state matches the answer. The board, water levels and card queue have fixed orders. Rail tracks form an unordered set of undirected edges. Public prompts describe how to classify the pre-action state. In Board, Tank and Queue Editor, each instance supplies twenty histories of four to eight actions. Together they identify the state-dependent effects within the simulator's rule family. The held-out questions use fresh inputs. For all four environments, `given_rules` supplies the effects explicitly. In that condition, each question includes a top-level `rules` JSON object and instructions for applying it.

| Environment | Instances | Task |
| --- | --- | --- |
| [Board transitions](state_prediction_env/README.md) | P01–P12 | Predict the complete board after one click. |
| [Tank transitions](tank_env/README.md) | TK01–TK12 | Predict all four water levels after opening one specified valve. |
| [Queue Editor](queue_editor_env/README.md) | Q01–Q12 | Predict the complete six-card queue after one key press. |
| [Rail Junction](rail_junction_env/README.md) | R01–R12 | Predict the complete track map on the counterfactual split (144 items across 30 matched stimuli). |


BR01 business lookup is [archived](archives/2026-11-20_br01_business_lookup/README.md).

## Run locally

Use a checkout with Git symbolic links enabled. On Linux and macOS this is the normal checkout mode. On Windows, WSL on its Linux filesystem is one option. Initialize the two pinned dependencies for methods that use them.

```sh
git submodule update --init -- Trace2Skill skill_pyramid
python -B -m email_classification_env instances
python -B -m order_checkout_env show --instance OD01 --case Q01 --condition direct
python -B code_review_routing_pilot/episode.py prompt CO01 Q01 --balanced --condition direct
python -B -m hotel_booking_env messages HT01 Q01
python -B -m multi_select messages GB01 Q01
python -B -m multi_select messages OL01 Q01 --condition given_rules
python -B -m report_refresh_env show --mode grouped --instance R01 --case T01 --condition given_rules
```

## Verify the shipped tasks

The fixture checks use local data and make no model calls. The isolation check repeats them while monitoring file access to retired inputs.

```sh
python -B verification/verify_release.py --fixtures-only --out results/fixtures.json
python -B verification/verify_isolation.py --fixtures-only --out results/isolation.json
```

The [dataset notes](ENGLISH_EDITION.md) identify variants, the version-matched Workflow backend and the frozen skills used for model evaluations. See the [shared pipeline tests](skill_experiments/TESTING.md) for additional regression coverage.

## Model evaluations

Use `python -m skill_experiments eval FAMILY INSTANCE METHOD` for held-out comparison runs. The [baseline comparison](experiments/BASELINES.md) defines the ten planned conditions and the shared per-instance Qwen skills used by the final three.

Mount local Qwen weights at `storage/models/Qwen3-4B/`. Install the dependencies for the chosen method and configure its endpoint URL, physical GPU index and GPU UUID. Relative paths in a configuration resolve against the configuration file. CLI paths resolve against the working directory. Use a fresh output directory for each run. Shell wrappers use `BENCH_PYTHON`, then `.venv/bin/python`, then Python on `PATH`.

- [Four-family evaluation runners and the gift-only native pair](experiments/README.md)
- [Qwen runtime](qwen3_runtime/ENVIRONMENT.md)
- [Shared experiments and Trace2Skill](skill_experiments/README.md)
- [Pinned upstream versions](TRACE2SKILL.md)
- [Offline SkillRefiner for email, checkout, puzzle, workshop and supplier review](SKILLREFINER.md)

The original six-environment publication is available under the [english-20261115 tag](https://github.com/alex-jojo/bench/tree/english-20261115/releases/english_20261115).
