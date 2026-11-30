# Component installation | CU01–CU12

**CU01** · [Training generator](../../../component_upgrade_env/install_dataset.py) · [Held-out order definitions](../../../component_upgrade_env/install_dataset.py) · [Protocol](../../../component_upgrade_env/installation.py) · [Grader](../../../component_upgrade_env/installation.py) · [Native package](../../../component_upgrade_env/)

`training(instance)` replays the public training episodes and `ORDERS[instance]` supplies the held-out orders. The [runner-native archive](../../../dependency_trajectories/data/component.zip) contains the recorded training runs. The fixture directories named v5 describe earlier editions.

See the [runner-native training logs and test verification](../../../dependency_trajectories/README.md) for the scripted CPU trajectories.

The v5 edition uses a supplier-locked release of each of eleven typesetting components. An order specifies the outputs to deliver and the components already available on its single work image. Each installation tool takes the current work_order_id and installs one component. Every required input must already be present. Inspection reports progress and submission validates the requested delivery.

Each of the twelve suppliers has a fixed dependency graph, twelve test orders and twenty public training histories. All suppliers use the same eleven components, tool descriptions and budgets. Only the given-rules arm receives the selected supplier's dependency table. The original CU01 graph is shown below, with arrows from a prerequisite to its consumer.

```mermaid
flowchart LR
    Runtime --> Glyph --> Font --> Text --> Layout --> PDF --> Export
    Text --> Screen --> Preview
    Glyph --> Raster --> Print
```

Each column below names the component's direct prerequisite for that supplier. The other links follow the CU01 diagram.

| Instance | Layout requires | PDF requires | Screen requires | Raster requires |
|---|---|---|---|---|
| CU01 | Text | Layout | Text | Glyph |
| CU02 | Text | Layout | Layout | Glyph |
| CU03 | Text | Layout | Raster | Font |
| CU04 | Text | Layout | Glyph | PDF |
| CU05 | Text | Layout | Raster | Text |
| CU06 | Text | Layout | Font | Layout |
| CU07 | Text | Raster | Layout | Layout |
| CU08 | Text | Raster | Text | Layout |
| CU09 | Font | Layout | Text | PDF |
| CU10 | Font | Raster | Layout | Text |
| CU11 | Font | Layout | PDF | Text |
| CU12 | Font | Layout | Raster | Text |

Each supplier receives the same six pairs of order templates. The supplied stock includes the prerequisites that its own graph requires. Q01 starts with Text and its prerequisites ready and requests Export and Preview. CU01-Q01 takes five installations and one submission. On CU02-Q01, Screen must wait for Layout. On CU03-Q01, Screen needs Raster, adding an installation. Q02 requests Export alone. The remaining pairs vary the delivery or the stock and include an order ready for immediate submission.

## Prompts and scoring

The grouped-ledger format uses common system instructions and a single JSON work order. Both conditions include tool descriptions and their outputs. Send one tool call, stop after its closing brace, and wait for the receipt before sending another call or submitting. An `invalid_action_format` receipt means the reply executed zero actions. Given rules adds a reference_context with per-tool requires_all and produces lists. A separate English skill-writing prompt uses shared tool descriptions, instructions and twenty public CPU histories (ten successful and ten unsuccessful).

Each order has one image, eleven work units and thirteen calls. Installing an already ready component or attempting an installation with missing inputs voids the image. Installation with zero work units leaves the image untouched. Inspection and submission cost one call each and zero work units. Independent legal installations can be reordered. The evaluator records successful delivery, success with the minimum number of calls, and the fraction of newly needed installations plus correct submission completed. Acceptance runs the requested feature fixtures on the resulting image.

## Run from the bench repository root

```sh
.venv/bin/python -B -m component_upgrade_env verify
.venv/bin/python -B -m component_upgrade_env verify --instance CU12
.venv/bin/python -B -m component_upgrade_env show CU01-Q01 --condition direct
.venv/bin/python -B -m component_upgrade_env show CU01-Q01 --condition given_rules
.venv/bin/python -B -m component_upgrade_env show-induction --instance CU12
.venv/bin/python -B -m component_upgrade_env show CU01-Q01 --condition skill --skill-file my_skill.txt
.venv/bin/python -B -m component_upgrade_env play CU01-Q01
.venv/bin/python -B -m component_upgrade_env build /tmp/installation-suite
```

Use the `build` command above to generate the current suite locally. Orders, public tool receipts, and terminal grades use the grouped-report contract. Joint deliveries encode every required output in the string `required_output`, joined by ` AND `. The archive includes the [v5 single-action edition](../../../archives/component_upgrade_env/data/installation_suite_v5_single_action/), the [original twelve-instance edition](../../../archives/component_upgrade_env/data/installation_suite_v5/), and [single-instance fixtures v1–v5](../../../archives/component_upgrade_env/data/). Each installation suite includes public questions and histories and private rules and answer keys for each instance.

The paired runners evaluate all twelve suppliers by default (288 episodes). Select individual suppliers with `--instances CU02 CU07`, or the original 24 episodes with `--instances CU01`. The vLLM runner uses up to 24 concurrent episodes by default. The run manifest records the selected instances. Audit a run with the source snapshot that produced it.

See the [earlier single-action evaluation](../../../archives/component_upgrade_env/evaluations/v5_single_action_20261123/README.md) for results from that edition.
