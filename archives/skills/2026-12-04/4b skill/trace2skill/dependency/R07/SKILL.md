---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Validation Checks
- **Check prerequisites**: Verify required outputs (e.g., `dictionary_attached`, `account_index`) exist before using `expand_account` or other tools.
- **Avoid premature expansion**: Do not expand groups until the worksheet confirms the group is exposed.
- **Single-use rule**: Apply each operation only once and ensure all prerequisites are met before execution.
- **Pre-check available outputs**: Confirm `dictionary_attached` exists before calling `load_dictionary`.
- **Check irreversibility**: Avoid applying operations that void candidates (e.g., reusing already performed tools).

### Tool Order
1. Always load dictionary with `load_dictionary` before indexing accounts with `index_accounts`.
2. Follow the sequence: `load_dictionary` → `index_accounts` → `expand_account` → `expand_period` → `expand_store` → `map_lines` → `aggregate` → `publish`.
3. Use `inspect` to confirm all prerequisites exist before processing.

### Reference: Check initial data patterns
See references/check-initial-data.md for guidance on leveraging starting stock.

### Critical Processing Order
1. Always expand period and account groups first to ensure required outputs are available.
2. Apply the specific tool that generates the target output directly.
3. Skip initial inspections unless verifying intermediate states.
4. Publish immediately when the worksheet meets the deliverable.

### Required Tools
- `load_dictionary`
- `index_accounts`
- `expand_account`
- `expand_period`
- `expand_store`
- `map_lines`
- `aggregate`
- `publish`

### Verification Steps
- Use `inspect` to confirm dictionary is already attached (`dictionary_attached`) before calling `load_dictionary`.
- Validate store/period/account groups are expanded before mapping/aggregation.
- Check for existing `store_totals` before attempting aggregation.
- Ensure `store_expanded` is available from starting stock before expanding stores.
- Confirm `mapped_rows` meets delivery criteria before publishing.

### Warnings
- DO NOT perform inspections after the required output has been confirmed. This wastes work units and obscures the path to the deliverable.
- Avoid redundant operations like `index_accounts` and `aggregate` when not needed.
- Use pre-existing `store_expanded` from starting stock when available.
