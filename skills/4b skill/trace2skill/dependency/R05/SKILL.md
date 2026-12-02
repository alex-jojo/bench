---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Principles
- Always target the exact required output first (e.g., `load_dictionary` for `dictionary_attached`)
- Publish immediately after confirming the required output is achieved
- Avoid unnecessary expansions (e.g., `expand_account`, `expand_period`) unless explicitly required by the task

### Required Tool Sequence
1. Always execute `index_accounts` before `load_dictionary`
2. Execute `map_lines` only after both `index_accounts` and `load_dictionary` are completed
3. Publish only when `mapped_rows` matches the target output

### Expansion Order
Follow account → period → store group expansion sequence to unlock required outputs.

### Workflow Steps
1. Load dictionary to attach account definitions
2. Expand account group first (`expand_account`) to materialize `account_expanded`
3. Then expand period group (`expand_period`) to materialize `period_expanded`
4. Finally expand store group (`expand_store`) to materialize `store_expanded`
5. Map lines using `map_lines` to assign reporting lines
6. Publish when `store_expanded` is produced and all required outputs are materialized

### Validation Checks
- Verify dictionary is attached before using `map_lines`
- Ensure `index_accounts` is completed before mapping
- Confirm `store_expanded` is available before aggregation
- Always validate `available_outputs` before publishing

### Critical Checkpoints
- Always validate that `mapped_rows` is produced before aggregate
- Ensure `store_totals` only used when grouping keys are confirmed
- Never apply aggregate without verified grouping keys
- Check that no prerequisites are missing before using `publish`

### Efficiency Principle
Avoid redundant operations. Only use tools directly required for the task.

### Prerequisite Checks
Verify all prerequisites (e.g., `source_rows`, `account_index`) exist before applying processing steps. Use inspection to validate worksheet state at each stage.
