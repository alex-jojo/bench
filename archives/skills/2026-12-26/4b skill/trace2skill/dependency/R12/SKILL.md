---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always expand account and period groups before store expansion. Use `inspect` to verify available outputs before processing. Follow the sequence: expand_account → expand_period → index_accounts → load_dictionary → map_lines → aggregate → publish. Validate that `account_expanded` and `period_expanded` exist before calling `expand_store`. Confirm "account_index" is in starting_stock before calling index_accounts. Check available_outputs list before applying any processing tool. Do not reapply tools whose outputs are already provided as starting_stock.

### Required Workflow
1. Check available outputs first to avoid redundant expansions
2. Follow sequence: load_dictionary → map_lines → aggregate
3. Always expand account group first (expand_account)
4. Then expand store group (expand_store)
5. Finally expand period group (expand_period)

### Prerequisite Checks
- Expand exposed groups (e.g., period, store) before dependent operations
- Validate all required expansions are completed before publishing

### Validation Steps
- Use inspect to verify intermediate results
- Only perform operations necessary for store_totals

### Publication Criteria
Publish only when all required group expansions are completed and worksheet meets deliverable criteria



### Warning
- Do not skip validation checks or reorder tools
- Only inspect when verifying critical state changes (e.g., after dictionary attachment)
- Avoid redundant operations like `load_dictionary` unless required by the target output

## Prescribed Tool Order
load_dictionary → map_lines → aggregate

## Minimal Steps
Perform only necessary processing steps

## Output Verification
Check available outputs after each step to maintain workflow integrity


## Operation Ordering Guide

Use this guide to ensure logical flow:
- Expand account groups first to expose period groups.
- Always inspect the worksheet state before critical operations.
- Reorder operations if dependencies are unclear.
- Follow the required tool sequence: expand_account → expand_period → index_accounts → load_dictionary → map_lines → aggregate → publish.

## Validation Checks

- Confirm "account_index" is in starting_stock before calling index_accounts
- Check available_outputs list before applying any processing tool
- Avoid reprocessing outputs already provided as starting_stock
- Use `inspect` to verify the state of the worksheet before applying operations with prerequisites

## References

### workflow-patterns.md
- Contains patterns for checking available outputs, tool validation, and prerequisite checks