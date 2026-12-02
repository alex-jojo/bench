---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## New Section

## Critical Processing Order
1. **Load dictionary first**: Use `load_dictionary` to attach reference data before any mapping operations.
2. **Expand strategically**: Follow account → store → period group expansion order to unlock dependencies.
3. **Map before aggregate**: Run `map_lines` to classify source rows before using `aggregate` to generate store totals.
4. **Publish immediately**: Submit via `publish` when required outputs (e.g., `mapped_rows`, `store_totals`) are fully generated.


## Verification Checkpoints
- After `load_dictionary`, confirm `dictionary_attached` appears in `available_outputs`.
- After expansion operations (`expand_account`, `expand_store`, `expand_period`), verify required source data (e.g., `source_rows`) is available.
- Before `map_lines`, ensure prerequisite indexes (e.g., `account_index`) are complete.
- Before `aggregate`, confirm `mapped_rows` exists.
- Before `publish`, validate all target deliverables (e.g., `store_totals`) are explicitly listed in `available_outputs`.


## Best Practices
- **Prerequisite indexing**: Run `index_accounts` first to ensure mapping operations have required account-to-record linkage.
- **Output reuse**: Reuse supplied and completed outputs to avoid redundant processing.
- **Timely submission**: End the order immediately when deliverables are complete to optimize work units.


## Critical Warnings
- ⚠️ Do not assume data availability: Always use `inspect` to verify prerequisites (e.g., `source_rows`, `dictionary_attached`) before processing.
- ⚠️ Do not skip expansions: Unopened groups cannot be processed even if their contents appear in deliverables.
- ⚠️ Publication is final: Ensure the worksheet exactly matches the requested deliverable before calling `publish`.


## Common Pitfalls
- ⚠️ Expanding accounts without attaching the dictionary (use `load_dictionary` first)
- ⚠️ Performing irrelevant expansions (e.g., period expansion when account processing is required)
- ⚠️ Reapplying existing outputs (check `inspect` results first)
- ⚠️ Assuming `expand_account` produces `source_rows` (it produces `account_expanded` instead)
- ⚠️ Proceeding without inspecting available outputs after critical steps