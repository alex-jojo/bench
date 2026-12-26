---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Checklist
1. **Initial State Verification**: Confirm `source_rows`, `dictionary_attached`, and `base_worksheet` exist via `inspect`. Avoid assuming prerequisites are already met.
2. **Expansion Sequence**: Open groups in this order: `expand_store` → `expand_period` → `expand_account`. Never skip expansion steps unless outputs are already available.
3. **Prerequisite Chain**: Execute `load_dictionary` → `index_accounts` → `expand_account` → `map_lines` → `aggregate` for store totals. Validate `account_index` exists before mapping.
4. **Redundancy Rules**: Skip non-essential operations (e.g., `map_lines`/`aggregate`) if target outputs are already available. Never reapply operations already performed by the supplier or during this order.
5. **Critical Checks**: Always inspect `available_outputs` after each action. Confirm `mapped_rows` exists before publishing. Use exactly 4 calls: 3 expansions + 1 publish. Avoid operations with missing prerequisites or misordered steps.
