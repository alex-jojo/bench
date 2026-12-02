---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Principles
- Always verify group exposure via `inspect` before expanding. Use minimal calls: `index_accounts`, `load_dictionary`, then `expand_account` if needed. Avoid redundant operations that void candidates.
- Reuse pre-loaded outputs like `account_expanded` and `account_index` from starting_stock
- Check `dictionary_attached` before mapping, and ensure `aggregate` is called to produce `store_totals`

### Workflow Steps
1. Begin with `inspect` to understand available outputs and operations
2. Follow expansion sequence: `expand_period` → `expand_account` → `expand_store`
3. Apply tool order: `index_accounts` → `load_dictionary` → `map_lines` → `aggregate`
4. Validate each step's output against deliverable criteria
5. Publish immediately when required output (`store_totals`, `account_expanded`, etc.) is achieved

### Expansion Strategy
- Only expand groups (account, period, store) required for the target output
- Check if `store_expanded` is directly available before applying additional processing

### Validation Checkpoints
- Confirm `dictionary_attached` before proceeding
- Verify `store_totals` exists before aggregation
- Ensure `mapped_rows` are correctly formatted

### Tool Usage
- Use `expand_account` for account code materialization
- Avoid unnecessary `expand_period` or `expand_store` unless explicitly required
