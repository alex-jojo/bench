---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Required Tool Sequence
1. Always start with `load_dictionary`
2. Follow with `index_accounts`
3. Expand store groups with `expand_store`
4. Expand period groups with `expand_period`
5. Call `aggregate` before `map_lines` to ensure `store_totals` is available
6. Use `map_lines` only after `aggregate` completes

### Prerequisite Checks
- Verify `dictionary_attached` exists before `index_accounts`
- Confirm `account_expanded` is available before `expand_account`
- Ensure `store_expanded` is present before `expand_store`
- Check `store_totals` exists before `map_lines`

### Verification Steps
- Inspect available outputs after each operation
- Validate group exposure status before expanding
- Confirm prerequisite outputs exist before executing dependent tools

### Do Not
- Reapply `load_dictionary` if already attached
- Skip `load_dictionary` or `index_accounts` before expanding groups
- Attempt `map_lines` without completing `aggregate`
- Apply mapping or aggregation without explicit need
- Process redundant data when clear path exists
- Delay publishing until unnecessary steps are completed
- Call `expand_account` or `expand_store` if `account_expanded`/`store_expanded` are already in starting stock
- Apply mapping/aggregation without explicit need

### Acceptance Criteria
- Only publish when worksheet meets deliverable requirements
- Avoid redundant operations by checking prerequisites before applying tools
- Validate outputs before processing (e.g., confirm `store_totals` is ready before aggregation)
