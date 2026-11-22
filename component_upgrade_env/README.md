# CU01 | Component upgrade

CU01 models one typesetting installation with one release per component in a shared scope. Its eleven components form a seven-node export path and two branches. Preview joins at Text and Print joins at Glyph. The release contract matches the proposed component diagram. Package names and available releases are public. The compatibility table is private unless the condition supplies rules.

The arrows point from a consumer to the component it loads.

```mermaid
flowchart LR
    Export --> PDF --> Layout --> Text --> Font --> Glyph --> Runtime
    Preview --> Screen --> Text
    Print --> Raster --> Glyph
```

The actor receives a work order, an initial installation (which can include unfinished changes), release targets, pins and an objective. Each check or submission proposes a patch relative to the initial snapshot. Checks execute a deterministic document fixture through the export, preview and print paths. There is no package download or system modification. Submission is terminal. The three-call budget allows up to two checks before submission. Independent work orders always begin with fresh histories.

The benchmark accepts any working manifest that satisfies the targets and pins and attains the stated optimum. Highest-PDF orders prioritize the backend release, then the number of changed packages. Fewest-changes orders have a single objective. Evaluation enumerates all 1,728 installations independently of the simulated feature calls. Exactly four installations satisfy the entire version table.

## Work orders

| Pair | Initial condition | Difference within the pair |
|---|---|---|
| Q01 / Q02 | Intact legacy installation | Preview may change / Preview pinned |
| Q03 / Q04 | New glyph engine and runtime already staged | Screen may change / Screen pinned |
| Q05 / Q06 | Layout and preview partially staged | Fewest changes / highest compatible PDF first |
| Q07 / Q08 | Modern installation after a runtime rollback | Runtime may change / Runtime pinned |
| Q09 / Q10 | New font package already staged | Font pinned / Font may change |
| Q11 / Q12 | Inconsistent print-ready workstation | Require PDF v3 / require PDF v2 |

## Run from the bench repository root

```sh
.venv/bin/python -B -m component_upgrade_env verify
.venv/bin/python -B -m component_upgrade_env show CU01-Q01 --condition direct
.venv/bin/python -B -m component_upgrade_env show CU01-Q01 --condition given_rules
.venv/bin/python -B -m component_upgrade_env show-induction
.venv/bin/python -B -m component_upgrade_env show CU01-Q01 --condition skill --skill-file my_skill.txt
.venv/bin/python -B -m component_upgrade_env play CU01-Q02 --condition given_rules
.venv/bin/python -B -m component_upgrade_env build /tmp/cu01-fresh-fixtures
.venv/bin/python -Bu -m component_upgrade_env.run --url http://127.0.0.1:18308 --out component_upgrade_env/data/new_pair
.venv/bin/python -B -m component_upgrade_env audit component_upgrade_env/data/new_pair
```

The current edition is under `data/fixtures_v3`. Submission requires the exact changes from a check that passed all three features. The final call is reserved for submission. An episode ends unsubmitted if only one call remains without a passing check. Actions must be plain JSON with a single top-level action key. The earlier report-format edition is archived under `data/fixtures_v2` and the original edition under `data/fixtures_v1`. The build command reproduces the current edition in a fresh destination. Public files contain the interface, twelve work orders and twenty scripted CPU training replays. Private files contain the mechanism, author rules, accepted change sets and verification certificate. Training probes distinguish every single allowed-release membership change on the specified fixed topology.

The solving prompt follows the grouped-ledger report format. The system describes the task, tools and action format. The user message contains the work order, release targets and pins, starting installation, available releases, call budget, submission tool and tool descriptions. Both baselines use this same prompt. Given rules adds the complete version table as JSON text in `reference_context` with kind `rules`. To use a previously written skill with `show` or `play`, supply its text with `--condition skill --skill-file PATH`.

The separate skill-writing prompt uses the report's `shared` and `trajectories` fields. It includes the public common instructions, tools and all twenty public training histories (ten successful and ten unsuccessful). Each history has its starting order, observed actions and results, and recorded outcome. The paired evaluation runner uses the direct and given-rules conditions.

The runner uses the existing Qwen3-4B service, native thinking, temperature 0.6, top-p 0.95, top-k 20 and 4,096 output tokens per call. Each condition and case has its own transcript. Incomplete generations consume an invalid turn. Transport errors interrupt the run and are reported separately from model failures. The audit reconstructs messages from scratch, replays model actions and checks raw responses against recorded grades.

## Qwen3-4B baseline for v3

Each condition ran the same twelve work orders. A valid check returns the three feature results. An optimal submission also satisfies the work order's required releases, pins and objective. All 24 trajectories passed replay verification.

| Condition | Orders with a valid check | Orders passing all three checks | Optimal submissions |
|---|---:|---:|---:|
| `direct` | 11/12 | 0/12 | 0/12 |
| `given_rules` | 10/12 | 2/12 | 2/12 |

The given-rules condition solved CU01-Q06 and CU01-Q07.
