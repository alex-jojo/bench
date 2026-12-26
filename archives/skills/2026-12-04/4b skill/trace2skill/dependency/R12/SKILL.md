---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Tool Order

1. Always start with `load_dictionary` to attach the account dictionary.
2. Follow: `load_dictionary` → `index_accounts` → `expand_store` → `map_lines` → `aggregate` → `publish`. Deviating from this order invalidates dependencies.
3. Verify `dictionary_attached` exists before expanding periods or accounts.
4. Only expand store/period accounts if required for deliverables.

### Validation Steps

- After `load_dictionary`, inspect to confirm `dictionary_attached` is present.
- Before `expand_store`, verify period/group is exposed via `inspect`.
- Before `map_lines`, ensure `period_expanded` and `account_index` exist.
- Before publishing, validate: `store_totals` exists, `period_expanded` is expanded, and `account_index` is built.

### Pre-Expansion Checks

Before expanding groups:
1. Use `inspect` to verify target group is exposed.
2. Confirm prerequisite outputs (e.g., account index, dictionary) are attached.
3. Avoid expanding if group is not in expandable state.
4. Validate worksheet state before applying any processing tool.

### Required Workflow
1. Identify critical outputs (e.g., `period_expanded`) first and apply corresponding tools directly.
2. Apply only necessary tools with completed prerequisites.
3. Publish immediately after `mapped_rows` are complete and `store_totals` matches the target delivery.

### Critical Output Identification
Prioritize outputs like `store_expanded` and `period_expanded` to ensure context availability. Avoid unnecessary expansions unless explicitly required.

### Prerequisite Check
Always verify required outputs (e.g., `account_index`, `dictionary_attached`) before applying tools. Missing prerequisites void the current candidate and end the order.
