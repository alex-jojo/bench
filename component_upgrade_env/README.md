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
.venv/bin/python -B -m component_upgrade_env play CU01-Q02 --condition given_rules
.venv/bin/python -B -m component_upgrade_env build component_upgrade_env/data/fixtures_v2
.venv/bin/python -Bu -m component_upgrade_env.run --url http://127.0.0.1:18308 --out component_upgrade_env/data/new_pair
.venv/bin/python -B -m component_upgrade_env audit component_upgrade_env/data/new_pair
```

The deployed fixtures are under `data/fixtures_v1`. The build command requires a fresh destination. Public files contain the interface, twelve work orders and twenty scripted CPU training replays. Private files contain the mechanism, complete author rules, accepted change sets and verification certificate. Training probes distinguish every single allowed-release membership change on the specified fixed topology. The certificate does not establish recovery of arbitrary dependency graphs. Both evaluated conditions exclude training replays and answers.

The English prompt follows the work-order JSON action format in `workflow_dependency_env/core.py`. Both conditions receive identical initial messages except for the complete rule card inserted as `reference_context` in `given_rules`.

The runner uses the existing Qwen3-4B service, native thinking, temperature 0.6, top-p 0.95, top-k 20 and 4,096 output tokens per call. Each condition and case has its own transcript. Incomplete generations consume an invalid turn. Transport errors interrupt the run and are reported separately from model failures. The audit reconstructs messages from scratch, replays model actions and checks raw responses against recorded grades.
