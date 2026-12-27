---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: expand_account → expand_period → index_accounts → map_lines → aggregate → publish. Verify store_expanded, account_expanded, period_expanded, account_index, mapped_rows, and store_totals exist before proceeding. Ensure no operation is reapplied.

### Validation Checks
- Confirm dictionary_attached before loading
- Ensure account_index exists before mapping
- Verify mapped_rows fully completed before aggregation
- Check store_totals contains expected data
- Only publish when worksheet meets final deliverable requirements

### Resource Efficiency
Use minimal calls (5) and work units (3). Inspect initial state and target before starting. Avoid redundant operations and ensure irreversibility checks.


## Prerequisite Checks

- Before expand_account: confirm account_expanded is not already present
- Before expand_period: ensure period is exposed (check period_expanded output)
- Before map_lines: verify period_expanded and store_expanded are present
- Before load_dictionary: confirm dictionary_attached is in available_outputs
- Always inspect worksheet state before applying operations
- Expand outermost groups (store) first before nested groups (period)
- Confirm period_expanded is materialized before publishing
- Do NOT expand nested groups until outermost groups are confirmed expanded