---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Sequence
1. **Attach dictionary first**: Use `load_dictionary` to enable account indexing (required prerequisite for all mapping operations)
2. **Expand groups sequentially**: Execute `expand_store` → `expand_account` → `expand_period` to unlock `source_rows` output
3. **Index accounts**: Run `index_accounts` after dictionary attachment to create account-to-key mappings
4. **Map lines directly**: Execute `map_lines` using the account index to produce `mapped_rows` as the final output
5. **Aggregate conditionally**: Only use `aggregate` if store-level totals are explicitly required (not needed for base deliverables)
6. **Publish immediately**: Submit via `publish` once `mapped_rows` is confirmed and deliverable requirements are met

## Validation Checkpoints
- After `load_dictionary`: Verify `dictionary_attached` exists in available_outputs
- After `expand_store`: Confirm `store_expanded` is present
- After `index_accounts`: Validate `account_index` is available
- After `map_lines`: Ensure `mapped_rows` exists and matches expected structure
- Before `publish`: Check worksheet contains required deliverable outputs (e.g., `mapped_rows` or `store_totals`) and work units are sufficient

## Efficiency Guidelines
- Skip expansions (`expand_account`, `expand_period`, `expand_store`) unless required by deliverable
- Avoid redundant operations by checking `available_outputs` at each step
- Maximize reuse of supplied outputs to achieve ≤4 total calls
- Use `inspect` to validate work units before final `publish`


## Learning objective

### Prerequisite Verification
Before expansion operations (expand_store, expand_account, expand_period), use `inspect` to confirm:
- Required inputs exist (e.g., source_rows for map_lines, account_expanded for index_accounts)
- Logical sequence: expand_store → expand_account → expand_period → index_accounts → map_lines → aggregate (if needed)
- Skip expansions unless required for deliverable

## Learning objective

### Critical Workflow Dependencies
1. **Account Indexing First**: Always call `index_accounts` to produce `account_index` before any mapping operations.
2. **Expose Source Rows**: Use `expand_period` to generate `period_expanded` and make `source_rows` available for subsequent mapping.
3. **Sequential Mapping**: Apply `map_lines` only after both `account_index` and `source_rows` are available.
4. **Final Publication Check**: Verify `mapped_rows` exists before calling `publish` to ensure deliverable completeness.

## Learning objective

### Minimize Redundant Inspections
Only inspect after:
- New operations are applied
- Outputs change state
Avoid repeating inspections that show no new available_outputs information