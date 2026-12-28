# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each original posting using the `map_lines` tool after ensuring the account index and dictionary are loaded.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary using `load_dictionary` to enable mapping.
2. **Index Accounts**: Use `index_accounts` to build the account index linking source accounts to supplier record keys.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts.
4. **Publish**: Submit the worksheet for delivery once all required outputs are materialized.

## Retrieved Lessons
- **dependency-r04-r06**: The sequence `index_accounts` → `load_dictionary` → `map_lines` → `publish` reliably generates `mapped_rows` when initial expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are available.
- **publication-pipeline-coordination**: Coordinating group expansions, dictionary loading, and mapping in sequence ensures all prerequisites are met before publication.

## Execution Checklist
1. **Check for `dictionary_attached`**: If missing, run `load_dictionary` to attach the account dictionary.
2. **Check for `account_index`**: If missing, run `index_accounts` to build the account index.
3. **Run `map_lines`**: Assign reporting lines to source accounts using the loaded dictionary and account index.
4. **Validate `mapped_rows`**: Ensure `mapped_rows` is present in `available_outputs` before publishing.
5. **Publish**: Submit the worksheet using `publish` once all required outputs are materialized.

## Cautions
- **Missing Prerequisites**: If `dictionary_attached` or `account_index` is missing, the `map_lines` tool cannot be applied, voiding the candidate and ending the order.
- **Single-Use Operations**: Tools like `index_accounts` or `load_dictionary` cannot be reapplied after failure.
- **Order Dependency**: `index_accounts` must be applied before `load_dictionary` to ensure the account index is built.
- **Resource Constraints**: Monitor remaining work units and release candidates to avoid exceeding limits.

Current observations and environment feedback always override this skill.