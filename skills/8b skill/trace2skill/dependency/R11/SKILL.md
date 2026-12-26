---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify output availability in `available_outputs` before processing. Verify group exposure before expansion: Confirm groups are exposed in base worksheet or starting_stock. Use `inspect` to confirm required parent groups are expanded before nested expansions. After failures, re-evaluate workflows to identify alternative steps (e.g., mapping, aggregation). Critical workflow steps:
1. **Verify prerequisites**: Always inspect available_outputs before using tools like `map_lines` (requires `source_rows`) or `aggregate` (requires expanded groups).
2. **Expand all groups**: Explicitly call `expand_period`, `expand_store`, and `expand_account` for all required grouping keys before aggregation.
3. **Confirm completeness**: Use `inspect` to validate deliverables like `store_totals` exist before calling `publish`.

**Failure prevention**: Do not invoke tools without checking `inspect` output. Always expand exposed groups before aggregation. Never submit without verifying final outputs.



## New Section

## Critical workflow
1. Always expand period first to expose source data
2. Index accounts before mapping
3. Map lines directly to produce deliverables
4. Validate outputs match required deliverables before publishing

⚠️ Do not skip steps or perform redundant operations. Confirm all prerequisites (e.g., `dictionary_attached`, `account_expanded`) are met before processing.
## Learning objective

## Critical Steps
1. **Check `available_outputs`** before calling any processing tool
2. **Execute `map_lines`** to produce `source_rows` for deliverables
3. **Only expand groups** when their outputs are required for downstream processing
4. **Follow ordered execution**: `load_dictionary` → `index_accounts` → `map_lines` → `expand_period` → `expand_store` → `expand_account` → `aggregate`
5. **Validate dependencies** with `inspect` after each step

## New Section

## Common Pitfalls
- ❌ Redundant `load_dictionary` calls when `dictionary_attached` is already present
- ❌ Missing `map_lines` step prevents source row generation
- ❌ Premature group expansions create conflicting dependencies
- ❌ Skipping prerequisite checks leads to irreversible failures
- ❌ Expanding groups out of order (e.g., account before store)
- ❌ Aggregating without confirming expanded groups are fully available