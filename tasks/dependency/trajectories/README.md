# Runner-native dependency training trajectories

Each archive contains twenty scripted CPU episodes per instance, ten successful and ten failed. Each episode contains four to eight tool calls. A submission counts as one call. A fatal processing error ends the episode on the failing call. Each trajectory starts from a different training question. Verification compares the opening inventory and requested outputs after normalizing their order. Export-only questions are distinguished by installed releases, required releases, pinned components and optimization objective. The same check excludes overlap with each instance's twelve held-out questions. The manifest records the source and zero model calls. Fields that require a model response or tokenizer measurement contain JSON null.

## Four main environments

The four main environments have 48 instances and 960 training trajectories. Public-evidence planning passed all 576 held-out cases in CPU replay.

| Archive | Instances | Per-case files |
| --- | --- | --- |
| [Workshop](data/workshop.zip) | W01 through W12, released mechanisms | `STEPS.json`, `RESULT.json`, and each step's `call_folder/request.json` |
| [Grouped ledger](data/ledger.zip) | R01 through R12, grouped v10 | Numbered `request-01.json` and `step-01.json` files, then `grade.json` |
| [Component installation](data/component.zip) | CU01 through CU12, current work-order interface | `turns.json`, `grade.json`, and numbered `request-1.json` files |
| [Floor plan](data/floor_plan.zip) | FP01 through FP12 | Same file layout as grouped ledger |

## Additional editions

CU01S and revised W12 each contribute twenty training trajectories and twelve held-out cases to their own archive.

| Archive | Instance | Per-case files |
| --- | --- | --- |
| [Export-only upgrade](data/export_only.zip) | CU01S, v6 | Same file layout as component installation |
| [Revised workshop](data/workshop_revised.zip) | Revised W12 | Same file layout as released Workshop |

## Find a training question

The [training question index](data/training_questions.jsonl) lists the opening task, supplied stock or installed releases, and the archive, instance and trajectory ID for each question. Filter by archive and instance to see the twenty questions together. Verification rebuilds the index from the first public request of each recorded episode.

Open a case under its instance directory. For example, `CU01/CU01-R01/turns.json` contains the exact action text passed to the backend and its receipt. Workshop call folders are relative to the archive root. The released W12 and revised W12 use different dependencies and acceptance rules. The revised archive has its own twenty probes. Its twelve public evaluation orders are graded again under the revised mechanism.

## Reproduce the evidence check

Workshop, grouped ledger and component installation expose cumulative `process_score` in every public action receipt, including the terminal receipt. The score starts at zero. Each newly completed required operation and the accepted submission earn one share of the total (the number of initially missing required operations plus one). Other actions retain the previous score, including actions that end the order in failure. Each subsequent request includes the preceding receipt with its score. The final receipt agrees with `necessary_output_process_score` in the grade.

From the repository root, run the following commands with Python 3.10 or later.

```sh
python -B -m dependency_trajectories build
python -B -m dependency_trajectories verify
```

Verification regenerates the records on CPU, checks each action, public receipt and outcome, and checks the files against the published archives. It then reads the public opening, actions and receipts back from each archive. The [planner](public_plans.py) receives only that instance's public examples and the next public test order. The Floor Plan [planner](../floor-plan/source/inference.py) additionally uses the public design space of two registration methods, three wall/room precedence conventions and two door placement conventions. It compares those twelve alternatives against observed processing receipts. For each delivery target it tests every conjunction of the three deliverable artifacts against observed submissions and requires agreement on all reachable inventories. The backend grades the proposed actions after the planner returns them. [Verification results](data/verification.json) list every test case, its action count and the archive checksum.

For Workshop and component installation, the planner infers sufficient processing and submission conditions from observed inventories, including the prerequisites evidenced by supplied stock. The ledger verifier learns reachable state transitions. For CU01S, the planner ranks publicly observed working installations under the order's exact constraints and optimization objective. The verifier also checks the entire reachable Workshop and Ledger transition behavior, each component's prerequisite closure, and every CU01S release pair. CU01S training checks report the first incompatible link on a failed probe. Together with successful probes they identify all six links and all 38 version-pair entries, which determine export compatibility for all 432 installations. Model learning performance requires a separate model run.

## Build an individual environment

```sh
python -B -m workflow_dependency_env build-training --out workshop.zip
python -B -m workflow_dependency_env build-training --edition revised-w12 --out revised-w12.zip
python -B -m report_refresh_env.grouped_histories build --out ledger-fixtures
python -B -m component_upgrade_env build component-fixtures
python -B -m component_upgrade_single_env build export-only-fixtures
```

Ledger and export-only builds include `native_training.zip` at the output root. The full component suite writes it in each supplier's directory. Existing JSONL fixtures remain available to historical training readers. The runner-native archives include grading and replay diagnostics. Use `dependency_trajectories.native.public_history` to select the opening work order and public action/receipt pairs for a learner.
