---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always start with `inspect` to understand available outputs and target state. Follow this sequence: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`. Check available_outputs after each step to identify next actions.

2. Follow strict group expansion order: first expand period, then account, then store groups. Reuse pre-existing outputs like `account_index` and `dictionary_attached`. Publish only when `mapped_rows` is fully generated.

3. Validate that all required outputs (`store_totals`, `mapped_rows`) are generated before publication. Do not apply operations without their prerequisites. Confirm `source_rows` exists before `index_accounts`. Check `account_index` is available before `map_lines`. Verify `store_totals` is computed before publication.

4. Use `inspect` after each tool call to confirm output availability. Avoid redundant operations that consume work units or void existing processing steps. Load the account dictionary before mapping operations to enable accurate reporting line assignments.
