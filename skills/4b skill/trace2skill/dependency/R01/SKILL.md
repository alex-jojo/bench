# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: 1) Inspect initial state to verify base_worksheet, period_expanded, and store_expanded
2) Expand period group → expand_store → expand_account
3) Load_dictionary to attach account definitions
4) Index_accounts to build account index
5) Map_lines to assign reporting lines
6) Aggregate with grouping keys to produce store_totals
7) Publish only after verifying dictionary_attached, store_totals, and mapped_rows

DO NOT skip steps or reorder operations. Missing account_index or dictionary_attached will cause map_lines to fail. Use inspect after each operation to verify output state. Avoid reapplying operations already performed by the supplier.

Always verify prerequisites using `inspect` before applying tools. Check group exposures (e.g., `store_expanded`) before expansion. Follow tool order: `load_dictionary` → `expand_account` → `expand_period` → `expand_store` → `map_lines` → `aggregate`. Confirm `source_rows` availability before `map_lines`. Avoid redundant operations like `index_accounts` if `account_index` is already available. Use `load_dictionary` when mapping is required. Check `available_outputs` before each tool call to prevent invalid operations.

Link to [tool-order.md](references/tool-order.md) for validated processing sequences.


## Required Processing Order

Process tools in this sequence: expand_account → expand_period → expand_store → map_lines → aggregate. Do not skip steps. Use `inspect` to verify all outputs are present before publishing.

## File references/tool-order.md

## Tool Order
1. `expand_account` (opens account groups)
2. `index_accounts` (builds account index)
3. `map_lines` (requires `source_rows`)
4. `aggregate` (requires mapped rows)

Always inspect available_outputs before each tool call to confirm prerequisites.

