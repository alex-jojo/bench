---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify available outputs and dependencies before executing a tool. Expand account or period groups before store groups. Skip operations with missing prerequisites to avoid irreversible failures. Check if `dictionary_attached` is already present in available_outputs before attempting to load it. Follow the tool sequence: `load_dictionary` → `index_accounts` → `expand_account` → `expand_store` → `expand_period` → `map_lines` → `aggregate`. Re-inspect after account expansion to verify dictionary attachment.

Validate that the store group is exposed before calling `expand_store`. Always inspect available_outputs for required prerequisites (e.g., `dictionary_attached`, `account_expanded`) before executing mapping or aggregation steps. Do not reapply operations already present in starting_stock. Verify that all required outputs (e.g., `source_rows`) are produced before attempting to publish the worksheet.

DO NOT skip the `expand_account` step. Missing it will void the only candidate and end the order. DO NOT apply any processing after `period_expanded` is present on the worksheet. Always perform all explicitly required expansions (account, period, store) in order. Verify `period_expanded` is present before proceeding. Use `inspect` to confirm all required outputs are completed before publishing.

## Key Steps
1. Verify initial state matches `work_order_id` and target deliverable
2. Apply `expand_account` followed by `expand_store`
3. Confirm store key is materialized in `store_expanded`
4. Expand period group and verify `period_expanded` exists
5. Map lines using `mapped_rows`
6. Publish when worksheet meets target requirements

## Validation Checks
- Ensure `dictionary_attached` is present
- Verify `account_index` and `store_expanded` contain required keys
- Confirm no missing prerequisites for publish


## Tool Order and Prerequisites

## Tool Order and Prerequisites

1. Always complete `load_dictionary` before `map_lines`.
2. Verify `dictionary_attached` and `account_expanded` outputs exist before processing.
3. Follow this sequence: `load_dictionary` → `index_accounts` → `expand_account` → `expand_store` → `expand_period` → `map_lines` → `aggregate`.

## Reference: Tool Ordering and Prerequisites

[link: references/tool-ordering.md]