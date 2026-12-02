workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Mandatory Initialization**: Call `load_dictionary` first to ensure `dictionary_attached` is available before any group expansion or mapping operations.
2. **Group Expansion Priority**: After `load_dictionary`, expand required groups (period/account/store) immediately using `expand_period`, `expand_account`, or `expand_store` to unlock outputs. Verify output type (`store_expanded`, etc.) via `inspect` before proceeding.
3. **Mapping Dependency**: `map_lines` requires `account_index` (from starting_stock) and `dictionary_attached`. Confirm `mapped_rows` exists before calling `aggregate`.
4. **Prerequisite Guardrails**: Skip operations if outputs already exist (e.g., skip `index_accounts` if `account_index` is in starting_stock). Always inspect available_outputs before critical steps.
5. **Publication Safeguard**: Only publish when all deliverable-specific outputs (e.g., `store_expanded`, `mapped_rows`, or `store_totals`) are confirmed via `inspect`.

### Failure Prevention
- **Do not** assume starting_stock contains missing outputs (e.g., `source_rows`).
- **Do not** apply expansions (e.g., `expand_store`) without verifying `dictionary_attached` first.
- **Do not** execute `aggregate` without explicit confirmation of `mapped_rows`.
- **Do not** skip `load_dictionary` for any group expansion or mapping step.