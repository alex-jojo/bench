# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## New Section

## Critical workflow pattern
1. Confirm starting_stock includes base_worksheet and account_index
2. Expand store groups with expand_store
3. Expand account groups with expand_account
4. Expand period groups with expand_period
5. Map lines with map_lines using account_index and period_expanded
6. Aggregate results with aggregate if deliverable requires summary data
7. Publish only when deliverable outputs are complete and match requested format

See [workflow-patterns.md](references/workflow-patterns.md) for detailed expansion and publication patterns.
## Dependency Management
1. Always verify `mapped_rows` exists before expanding accounts/periods/stores
2. Follow tool chains: `index_accounts` → `load_dictionary` → `map_lines` → `expand_account`/`expand_period`/`expand_store`
3. Inspect available outputs before critical operations to avoid voiding the candidate state

### Critical Workflow Steps
1. **Always verify prerequisites**: Confirm account_index exists before using load_dictionary
2. **Prioritize core processing**: Build index_accounts before expanding groups
3. **Minimize expansions**: Only expand account/period/store groups when grouping is strictly required for downstream operations
4. **Load dictionary before period operations**: Ensure `load_dictionary` is completed before any period-related operations (e.g., `expand_period`)
5. **Expansion order constraints**: Expand outermost groups first, preserving nested group availability
6. **Required sequence**: Always call `index_accounts` → `map_lines` → `aggregate` for complete processing
7. **Validation checkpoint**: Confirm `mapped_rows` exists before attempting to publish

### Prerequisite Checks
Before using any processing tool, inspect available_outputs to confirm required inputs like source_rows are present. Missing prerequisites cause irreversible failures.

### Expansion Sequence Rule
When multiple groups are available, expand in the order they appear in the worksheet's outermost layer first.


## File references/workflow-patterns.md

## Account Expansion Pattern
Use expand_account before map_lines. Ensure account_expanded is available before processing lines.

## Publication Checklist
- All required outputs are present
- No unprocessed operations
- Deliverable matches requested format

