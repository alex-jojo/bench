---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Required Output Sequence
1. `load_dictionary` (dictionary_attached)
2. `index_accounts` (account_index)
3. `expand_account`/`expand_period`/`expand_store` (account_expanded, period_expanded, store_expanded)
4. `map_lines` (mapped_rows)
5. `aggregate` (store_totals)

### Publication Checklist
1. Use `inspect` to verify all required outputs (period_expanded, account_expanded, store_expanded)
2. Confirm `store_totals` is generated via aggregation
3. Only publish when all requirements are explicitly met in available_outputs



## Processing Sequence
1. Start with `inspect` to verify available resources
2. Load dictionary with `load_dictionary` before mapping or aggregation
3. Index accounts with `index_accounts` before expanding
4. Expand account/period/store groups in order: `expand_account` → `expand_period` → `expand_store`
5. Map lines with `map_lines` after expansion
6. Aggregate only if `store_totals` is required
7. Publish immediately when all required outputs (store_expanded, account_expanded, period_expanded) are available

## Prerequisites Check
- Verify `dictionary_attached` exists before mapping
- Confirm `account_index` is available before expanding
- Check `store_totals` availability before aggregation

## Tool Execution Guidelines
- Follow `load_dictionary → index_accounts → expand_account/expand_period/expand_store → map_lines → aggregate → publish` sequence
- Do not reapply voided candidates; terminate immediately if an operation fails
- Reuse pre-expanded groups from starting stock

## Output Verification
Before publishing, ensure:
- `store_expanded`, `account_expanded`, `period_expanded` are present
- `store_totals` is generated via aggregation
- All required outputs (mapped_rows, store_totals) are explicitly met in available_outputs
