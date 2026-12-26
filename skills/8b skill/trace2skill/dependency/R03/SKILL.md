---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Processing Order
1. Always perform `index_accounts` and `map_lines` before any group expansion
2. Expand store (`expand_store`) first, then period (`expand_period`), then account (`expand_account`)
3. Verify `mapped_rows` and `account_index` exist before expanding periods

⚠️ DO NOT expand groups without completing prerequisite processing steps

## Critical Workflow Requirements
1. **Prerequisite Validation**: Use `inspect` before executing tools like `map_lines`/`aggregate` to confirm required outputs (e.g., `index_accounts`, `period_expanded`, `store_expanded`, `account_expanded`) exist in available_outputs.
2. **Expansion Sequence**: Always perform `expand_store`, `expand_account`, then `expand_period` in sequence before processing. Verify these outputs exist via `inspect`.
3. **Processing Order**: Execute `index_accounts` before `map_lines`, and `aggregate` before `publish`. Never overwrite source_rows or deliverables (e.g., `store_totals`) once present.
4. **Completion Verification**: Confirm all deliverables (e.g., `mapped_rows`, `store_totals`) are fully processed via `inspect` before calling `publish`.
5. **Forbidden Operations**: Do not execute `map_lines`, `aggregate`, or any output-replacing operation if required deliverables (e.g., `source_rows`, `store_totals`) already exist in available_outputs.

## Initial State Verification
Verify initial state contains `base_worksheet` and `dictionary_attached` before processing. Perform minimal operations in this sequence: expand_store → expand_account → expand_period → index_accounts → map_lines. Confirm prerequisites (e.g., `account_expanded` must exist before `index_accounts`) to avoid voiding operations. Publish only when `mapped_rows` appears in available_outputs. Independent operations like expand_store and expand_account can be reordered, but follow output dependencies. Always confirm outputs match the requested deliverable before publication.


## Learning objective

## Key Precautions
1. **Always inspect** available_outputs first using `inspect` tool
2. **Verify prerequisites** exist before processing
3. **Check supplier outputs** against required deliverables
4. **Avoid redundant operations** - if `account_expanded` exists, skip `expand_account`

## Critical Workflow Checklist
1. Inspect initial state and target deliverable
2. Load dictionary before indexing accounts
3. Expand groups only when necessary for deliverable
4. Validate all prerequisites before processing
5. Publish only when worksheet meets delivery requirements