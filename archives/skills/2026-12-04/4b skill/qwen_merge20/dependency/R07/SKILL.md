

```markdown
# Skill: Work Order Processing with Required Output

## Application Procedure
1. **Inspect** the worksheet to verify if the required output is already available in `available_outputs`.
2. **If the required output is present**, proceed to **publish** the worksheet.
3. **If the required output is missing**, determine the necessary steps based on the deliverable:
   - For **`store_expanded`**: Expand `period`, `account`, and `store` in sequence.
   - For **`account_index`**: Load `dictionary_attached` (if not present), then apply `index_accounts`.
   - For **`mapped_rows`**: Apply `index_accounts`, then `expand_store`, then `map_lines`.
   - For **`store_totals`**: Apply `index_accounts`, `map_lines`, then `aggregate`.
   - For **`source_rows`**: Expand `store`, then publish (avoid unnecessary steps like `map_lines`).
4. **After completing required steps**, **publish** the worksheet if the deliverable is met.

## Conditional Rules
- **`expand_period`**: Required for `period_expanded` when `store_expanded` is needed. Must be applied before `expand_account` and `expand_store`.
- **`expand_account`**: Required for `account_expanded` when `account_index` or `store_expanded` is needed. Must be applied before `expand_store`.
- **`expand_store`**: Required for `store_expanded`. Must be applied after `expand_period` and `expand_account`.
- **`load_dictionary`**: Required if `dictionary_attached` is not in `starting_stock`. Applying it again when already attached voids the candidate.
- **`index_accounts`**: Required for `account_index`. Must be applied after `dictionary_attached` is loaded.
- **`map_lines`**: Required for `mapped_rows`. Must be applied after `index_accounts` and `expand_store`.
- **`aggregate`**: Required for `store_totals`. Must be applied after `map_lines` and `index_accounts`.
- **`source_rows`**: Must be preserved; applying `map_lines` or `aggregate` without `expand_store` voids the candidate.

## Resolved Cases
- **`store_expanded`**: Achieved via `expand_period → expand_account → expand_store`. Skipping any step voids the candidate.
- **`account_index`**: Generated via `load_dictionary → index_accounts`. Reapplying `load_dictionary` when already attached voids the candidate.
- **`mapped_rows`**: Generated via `index_accounts → expand_store → map_lines`. Missing `account_index` or `expand_store` voids the candidate.
- **`store_totals`**: Generated via `index_accounts → map_lines → aggregate`. Missing `map_lines` or `index_accounts` voids the candidate.
- **`source_rows`**: Achieved via `expand_store`. Applying `map_lines` or `aggregate` without `expand_store` voids the candidate.

## Unresolved Cases
- **Alternative paths**: Could `map_lines` or `aggregate` indirectly generate required outputs without explicit expansions? Evidence does not confirm this.
- **Order flexibility**: Can `expand_account` precede `expand_store` for `store_expanded`? The trajectory confirms a specific sequence is optimal, but reordering may be allowed if dependencies are satisfied.
- **Dictionary dependency**: Is `dictionary_attached` strictly required for `index_accounts`? The trajectory assumes it is, but untested alternatives exist.
- **Redundant steps**: Can `load_dictionary` be skipped if `dictionary_attached` is already present? The trajectory confirms it must be used when not present.

## Exceptions
- **Failed submissions**: A failed `publish` due to missing prerequisites (e.g., `store_expanded` or `account_index`) is evidence against that outcome for the observed case. No rule overrides this.
- **Irreversible voids**: Applying `expand_store` without `expand_account` voids the candidate. Similarly, applying `map_lines` without `account_index` voids the candidate.
- **Preloaded resources**: `dictionary_attached` in `starting_stock` requires `load_dictionary` to be applied only once. Reapplying voids the candidate.

## Notes
- **Minimal calls**: Prioritize steps that directly produce the required output (e.g., `expand_period` for `period_expanded`) to minimize calls.
- **Data preservation**: Avoid altering `source_rows` via `map_lines` if the deliverable is `source_rows`.
- **Precedence**: `expand_period`, `expand_account`, and `expand_store` must be applied in sequence for `store_expanded`. `index_accounts` must precede `map_lines` for `mapped_rows`.

This skill synthesizes the necessary steps, dependencies, and exceptions from the 20 sources to guide the agent on new tasks. unresolved cases are explicitly noted for further testing.
```