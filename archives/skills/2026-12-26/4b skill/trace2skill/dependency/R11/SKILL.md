---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Tool Order
1. Load dictionary (load_dictionary)
2. Index accounts (index_accounts)
3. Publish (publish)

### Prerequisite Check
DO NOT call tools requiring "dictionary_attached" until it is explicitly attached.

### Validation Checkpoints
1. Always use the tool that directly produces the required output (e.g., `expand_account` for `account_expanded`)
2. Inspect available outputs before publishing to confirm completion
3. Publish immediately after achieving the required output, not after unnecessary steps

### Required Processing Flow
1. Always call `index_accounts` to generate `account_index`
2. Expand account groups before period expansion
3. Verify all required outputs (store_totals, account_index) exist
4. Only publish when worksheet meets deliverable criteria

### Dependency Order
Always expand account groups first, then store groups, followed by period groups to ensure intermediate outputs are available for subsequent operations

### Tool Dependency Order
- Expand account group (expand_account)
- Call index_accounts
- Expand period (expand_period)
- Aggregate (aggregate)
- Map lines (map_lines)

### Publication Check
- Confirm all required outputs are present
- Ensure no missing prerequisites
- Validate worksheet meets deliverable criteria

### Output Verification
1. Always verify `available_outputs` contains required deliverables before publishing
2. Use `map_lines` to generate `source_rows` directly, not `aggregate`
3. Avoid applying `aggregate` unless `source_rows` are already present
4. Check for `source_rows` in `available_outputs` after step 4
5. Only apply `aggregate` if `source_rows` are missing and no other tool can generate them

### Key Principles
- Always inspect initial state to identify available outputs
- Load required dictionaries first (e.g., 'dictionary_attached')
- Publish immediately when all required outputs are confirmed
- Avoid unnecessary expansions unless required by the task

### Mandatory Expansion Checks
Always verify that the worksheet contains all required group expansions (e.g., period_expanded) as specified in the task target. If any required group is not expanded, perform the corresponding expand_operation before proceeding.
