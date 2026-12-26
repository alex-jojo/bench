---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Workflow Requirements
1. **Initial Verification**: Confirm starting_stock contains `base_worksheet`, `dictionary_attached`, and required expansions (`store_expanded` via `expand_store`)
2. **Mandatory Sequence**: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` before publication
3. **Expansion Hierarchy**: Expand outermost groups first (store/account) before inner groups (period)
4. **Pre-Operation Checks**: Always inspect available_outputs before critical operations

## Critical Validation
- `map_lines` requires `account_index`
- `aggregate` needs `mapped_rows`
- Publication is only permitted when worksheet contains exactly requested outputs

## Do Not
- Skip `index_accounts` or group expansions unless explicitly needed
- Apply operations to already processed outputs
- Publish without verifying `mapped_rows`/`store_expanded` completeness

## Operation Sequence
1. Inspect initial state to identify required operations
2. Expand_store (optional) to access source_rows
3. Load_dictionary to attach account dictionary
4. Index_accounts to create account_index
5. Map_lines using account_index to produce mapped_rows
6. Aggregate to generate store_totals from mapped_rows
7. Publish final output when required deliverables are complete
