---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Steps
1. **Inspect first**: Use `inspect` to confirm `base_worksheet` and `dictionary_attached` exist before processing
2. **Expand outermost groups first**: Process period → store → account to unlock nested data layers
3. **Verify prerequisites**: Ensure `account_index` and expanded source data exist before using `map_lines`
4. **Prioritize required outputs**: Generate `account_index` first as foundational step for mapping
5. **Publish immediately**: When deliverables (e.g., `store_expanded`) are complete, use `publish` without unnecessary processing

## Validation Checkpoints
1. Use `inspect` after each operation to confirm required outputs (e.g., `account_index`) exist in `available_outputs`
2. Validate deliverable alignment: only apply operations that produce requested outputs (e.g., `mapped_rows` for mapping tasks)
3. Never publish until worksheet matches deliverable exactly

> ⚠️ **Do not** attempt expansions or mappings without verifying prerequisite outputs exist in `available_outputs`.

> ⚠️ **Critical warning**: Missing prerequisites or incorrect order voids operations. Skipping preparatory steps (e.g., `load_dictionary`) will void subsequent operations and waste calls.


## Learning objective

## Validation Checkpoints
1. Confirm all expansions (e.g., `expand_store`) only apply to exposed outermost groups
2. Ensure required outputs like `store_expanded` are generated through valid processing
3. Inspect worksheet state before critical operations to avoid irreversible failures