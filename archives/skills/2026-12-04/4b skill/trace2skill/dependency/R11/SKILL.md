---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Key Workflow & Validation

### Required Tool Sequence
1. `load_dictionary` → `index_accounts` → `expand_account` → `map_lines` → `expand_period` → `aggregate` → `publish`
2. Always inspect available_outputs before expanding or applying operations
3. Expand groups in sequence: `account_expanded` → `store_expanded` → `period_expanded`

### Validation Checks
- Confirm `dictionary_attached` exists before `map_lines`
- Verify `store_totals` and `account_index` are present before `publish`
- Ensure `mapped_rows` exists before `aggregate`
- Do not reapply operations already in initial stock

### Publication Requirements
- Only publish when `store_totals` and `account_index` are fully populated
- Confirm `expand_account`, `expand_period`, and `expand_store` are fully expanded
- Avoid skipping `expand_period` for publication

### Failure Prevention
- Never expand stores before accounts
- Check prerequisites via `inspect` before processing
- Prioritize `mapped_rows` as final output before publication
