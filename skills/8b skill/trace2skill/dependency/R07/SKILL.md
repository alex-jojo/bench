---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Workflow Steps
1. **Initial state verification**: Confirm `base_worksheet`, `period_expanded`, and `dictionary_attached` exist in available_outputs
2. **Expansion sequencing**: Perform `period_expanded` → `account_expanded` → `store_expanded` to unlock `source_rows`
3. **Dictionary attachment**: Use `load_dictionary` directly when `source_rows` are available
4. **Indexing**: Apply `index_accounts` to create `account_index` prerequisite for mapping
5. **Mapping**: Execute `map_lines` only after confirming `dictionary_attached` and `account_index` are available
6. **Validation**: Inspect worksheet state before `publish` to ensure `mapped_rows` is the sole required deliverable
7. **Store totals**: Apply `index_accounts` → `map_lines` → `aggregate` to produce `store_totals` when needed

### Expansion Precautions
1. **Check prerequisites**: Ensure `dictionary_attached` and `account_index` are complete before expanding groups. Load dictionary with `load_dictionary` before `index_accounts`.
2. **Hierarchical expansion**: Expand in order: period → account → store. Confirm parent groups are expanded before nested groups. Inspect worksheet state after each operation.
3. **Avoid redundancy**: Do not reapply operations already in `available_outputs` or marked as completed by the supplier.

### Validation Checkpoints
- Confirm `source_rows` appears in available_outputs after store expansion
- Ensure no additional processing is needed before publication
- Verify required outputs match target schema exactly
- Validate `store_totals` exists before using `publish`
- Check all operations follow prerequisite sequence without reuse


## Learning objective

## Validate Intermediate States
Before executing any operation, confirm that:
1. The required input exists in available_outputs
2. The tool's produced output aligns with the deliverable's format
3. No redundant processing steps are needed

This prevents incorrect assumptions about tool functionality and avoids resource waste on irrelevant operations.