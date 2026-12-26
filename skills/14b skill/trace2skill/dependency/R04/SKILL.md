# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


See [references/dependency-checklist.md](references/dependency-checklist.md) for operation prerequisites and sequence requirements. See [references/deliverable-mapping.md](references/deliverable-mapping.md) for mapping target requirements to output names like `source_rows` and `store_totals`. See [references/workflow-patterns.md](references/workflow-patterns.md) for edge case handling and validation checklists.


## Final Processing Step
Directly apply `map_lines` to generate `mapped_rows` as an intermediate output, followed by `aggregate` to produce `store_totals` as the final deliverable. This ensures all required outputs are generated in sequence without intermediate overwrites.


## Validation Checkpoints
- Confirm required outputs are missing before applying expansion operations
- Verify publish is only attempted after all dependencies are satisfied
- Note preloaded outputs in starting_stock as available without processing
- Ensure no other outputs are required beyond the deliverable
- Confirm work units (7+) and calls (9+) are sufficient for single-step workflows
- Use `inspect` after critical operations (e.g., post-indexing, post-dictionary load) to confirm required outputs are present


## Prerequisite Steps
Always perform `load_dictionary` first to attach the account dictionary, enabling subsequent mapping operations. Verify `dictionary_attached` appears in `available_outputs` before proceeding. Confirm `period_expanded` is in `available_outputs` before calling `publish`.


## Critical Workflow Rules

1. **Verify Exposed Groups First**: Use `inspect` to confirm groups are exposed before using `expand_account`, `expand_period`, or `expand_store`.
2. **Check Prerequisites**: Always validate required inputs (e.g., `source_rows` for `map_lines`) via `inspect` before executing operations.
3. **Focus on Required Outputs**: Only perform operations directly contributing to the deliverable (e.g., `period_expanded` for period-specific data). Avoid redundant steps like unneeded expansions.
4. **Leverage Inspection Strategically**: Use `inspect` after key steps (e.g., post-indexing, post-dictionary load) to confirm worksheet state meets requirements.
5. **Follow Data Dependencies**: Sequence operations as: 1) `expand_store` → `expand_account` → `expand_period` (to unlock `source_rows`), 2) `load_dictionary` (produces `dictionary_attached`), 3) `index_accounts`, 4) `map_lines`, 5) `aggregate` (produces `store_totals`). Respect logical dependencies to avoid voiding candidates.
6. **Resource Planning**: Monitor work units via `inspect` and prioritize operations that generate required outputs first to prevent premature termination.
7. **Initial State Verification**: Before expansions, inspect the worksheet to confirm if `account_expanded`, `period_expanded`, `store_expanded`, or `source_rows` are already present in `starting_stock` to avoid redundant operations.
8. **Optimization**: Use exactly 3 expansion operations (store → account → period) followed by 1 publish for minimal call efficiency (4 total calls). Skipping period expansion will block access to source data needed for indexing.


## File references/deliverable-mapping.md

---
name: deliverable-mapping
description: Mapping between target requirements and output names
---

# Deliverable Mapping Checklist

## Required Output Identification
For a target requesting "Deliver one original posting per row with its period, store, source account and signed amount", the required output is **source_rows**.

## Validation Steps
1. After inspection, confirm `source_rows` is not already present in `available_outputs`
2. If missing, ensure processing steps explicitly generate this output (e.g., via `map_lines` if source data requires transformation)
3. Never assume output names - always cross-reference target wording with the public tool interface's output definitions

## File references/dependency-checklist.md

---
name: dependency-checklist
description: Critical operation prerequisites and sequence requirements
---

# Operation Dependency Checklist

## Required Inputs by Tool
| Tool         | Required Input         | Produced Output         |
|--------------|------------------------|-------------------------|
| map_lines    | source_rows            | mapped_rows             |
| aggregate    | mapped_rows            | store_totals          |
| expand_period| (none)                 | period_expanded       |
| index_accounts | period_expanded       | account_index         |
| load_dictionary | (none)              | dictionary_attached   |

## Mandatory Sequence
1. Use `expand_store` → `expand_account` → `expand_period` to access period-specific source data
2. Verify `source_rows` in `available_outputs`
3. Apply `load_dictionary` to produce `dictionary_attached`
4. Execute `index_accounts` to generate `account_index`
5. Apply `map_lines` after prerequisite is met
6. Use `aggregate` on `mapped_rows` for final totals

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Common patterns for validating and completing work orders based on observed success
---

# Workflow Pattern Reference

## Single-Step Store Expansion Pattern

**When to use**: When the deliverable requires only `store_expanded` output.

**Steps**:
1. Confirm `base_worksheet` is available (supplied by the task).
2. Execute `expand_store` to produce `store_expanded`.
3. Use `inspect` to verify the output meets deliverable requirements.
4. Call `publish` immediately if the worksheet is complete.

**Validation Check**:
- Ensure no other outputs are required beyond `store_expanded`.
- Confirm work units (7+) and calls (9+) are sufficient for this step.

**Example**: Task R01 successfully used this pattern with no resource constraints issues.

## Multi-Step Expansion Pattern

**When to use**: For deliverables requiring `store_totals`.

**Steps**:
1. Expand `store` → `account` → `period` to unlock `source_rows`.
2. Load dictionary (`load_dictionary`) to produce `dictionary_attached`.
3. Index accounts (`index_accounts`) to generate `account_index`.
4. Map lines (`map_lines`) to produce `mapped_rows`.
5. Aggregate (`aggregate`) to generate `store_totals`.
6. Call `publish` only when `store_totals` is confirmed in `available_outputs`.

**Optimization**: Use exactly 3 expansion operations (store → account → period) followed by 1 publish for minimal call efficiency (4 total calls).

