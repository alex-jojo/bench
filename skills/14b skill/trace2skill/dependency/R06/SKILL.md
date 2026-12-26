# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Prerequisite Verification
- Before applying expansion operations (expand_account, expand_period, expand_store), use `inspect` to confirm the target group is exposed. Expansion operations require the group to be explicitly exposed in the worksheet.
- Always check required prerequisites for a tool before invocation. Use the `inspect` tool to verify available_outputs contains all prerequisites (e.g., ensure `dictionary_attached` exists before calling `index_accounts`).
- Specifically verify `dictionary_attached` availability before executing `expand_account`.
- Skip operations already present in starting_stock (check initial available_outputs list).


## Operational Sequence
Prioritize the minimal pathway to the target output:
1. Verify structural dependencies before expansion operations (e.g., ensure `period_expanded` exists before `expand_store`).
2. For store expansion, first resolve period groups (`expand_period`), then mapping (`map_lines`), and finally store expansion (`expand_store`).
3. Complete all required expansions (e.g., `expand_store`) and indexes (e.g., `index_accounts`) before aggregation or mapping operations.


## Avoid Redundant Processing
- Do not reapply operations (load_dictionary, expand_period, etc.) that already exist in starting_stock.
- Use `inspect` early to identify which operations are already completed.
- Prioritize resource planning by checking work units availability before committing to processing steps.


## Critical Workflow Steps
1. **Verify prerequisites**: Before applying any processing tool, use `inspect` to confirm all required inputs are available in `available_outputs`.
2. **Check dependency order**: Ensure critical outputs like `source_rows` are generated before downstream operations (e.g., `map_lines` requires `source_rows`).
3. **Use inspection proactively**: Call `inspect` after each major step to validate worksheet state and resource availability.


## Processing Steps
1. Verify initial state contains `base_worksheet` and `dictionary_attached` from starting_stock
2. Execute `index_accounts` to produce required `account_index` output
3. Confirm `account_index` exists in available_outputs
4. Expand account groups using `expand_account` to generate `account_expanded`
5. Expand period groups using `expand_period` to produce `period_expanded` (if required)
6. Expand store groups using `expand_store` to generate `store_expanded` (if required)
7. Map lines using `map_lines` to produce `mapped_rows` (if required)
8. Aggregate data using `aggregate` to produce `store_totals` (if required)
9. Publish only when deliverable requirements are met


## Verification Requirements
- Use `inspect` to confirm required outputs are present before publication
- Ensure no duplicate operations are applied (single-use processing)
- Validate `store_totals` exists in available_outputs before calling `publish`
- Confirm `source_rows` availability before final publication


## Critical Expansion Sequence
1. Expand period groups first using `expand_period`
2. Follow with account expansion via `expand_account`
3. Finalize with store expansion through `expand_store`
This sequence ensures `source_rows` becomes available for delivery, enabling the final `publish` action.


## Workflow Execution Rules
1. **Initial State Check**: Use `inspect` first to verify available_outputs contains `account_expanded` and `dictionary_attached` before performing new operations.
2. **Reuse Rule**: Skip operations on outputs already present in starting_stock (e.g., no redundant `expand_account` if `account_expanded` is already available).
3. **Prerequisite Validation**: Only apply `map_lines` when both `source_rows` (from expand_store) and `account_index` (from index_accounts) are available in available_outputs.

See [Expansion Dependency Patterns](references/expansion-dependencies.md) for detailed examples of expansion prerequisites and validation patterns.
See [references/processing-checklist.md](references/processing-checklist.md) for detailed steps on inspection and processing order validation.


## File references/expansion-dependencies.md

# Expansion Dependency Patterns
This reference provides examples of expansion prerequisites and validation patterns for workflow dependency skills.

## File references/processing-checklist.md

---
name: processing-checklist
description: Step-by-step validation for workflow dependencies
---

# Processing Validation Checklist

## Before Applying Transformations
1. Use `inspect` to check available_outputs
2. Confirm required deliverables are present and not at risk of being overwritten
3. Verify work units are sufficient for planned operations

## Processing Order Rules
- Never apply map_lines if source_rows is required in the deliverable
- Aggregate only after confirming mapped_rows is the required output
- Always validate processing sequence against the target deliverable

## Error Prevention
- If unsure about processing order, inspect first
- Avoid assuming output requirements from previous tasks
- Check for existing indexes/dictionaries that may affect processing

