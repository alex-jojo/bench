# Reporting-Line Mapping for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by leveraging the base worksheet and account dictionary to generate `mapped_rows` for delivery.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to unlock mapping capabilities.
2. **Index Accounts**: Build the batch index linking source accounts to supplier records.
3. **Map Lines**: Assign reporting lines to postings using the dictionary and index.
4. **Publish**: Submit the final `mapped_rows` output once prerequisites are met.

## Retrieved Lessons
- **Load Dictionary First**: `load_dictionary` is a prerequisite for `map_lines` (dependency-r12-r17).
- **Index Accounts**: Requires `account_expanded` (from `expand_account`) to generate `account_index` (dependency-r12-r09).
- **Avoid Unnecessary Expansions**: If `account_expanded` is already present in `starting_stock`, skip `expand_account` (dependency-r12-r06).
- **Direct Mapping**: `map_lines` can produce `mapped_rows` directly if `account_index` is available (dependency-r12-r05).

## Execution Checklist
1. **Check Dictionary Attachment**: Use `load_dictionary` if `dictionary_attached` is missing.  
2. **Expand Account Group**: Execute `expand_account` to unlock `account_expanded` (required for `index_accounts`).  
3. **Index Accounts**: Run `index_accounts` to generate `account_index` using `account_expanded`.  
4. **Map Lines**: Apply `map_lines` after `load_dictionary` and `index_accounts` to produce `mapped_rows`.  
5. **Publish Output**: Use `publish` when `mapped_rows` is available and all prerequisites are satisfied.

## Cautions
- **Prerequisite Failures**: Missing `dictionary_attached`, `account_expanded`, or `account_index` will void the order.  
- **Resource Limits**: Ensure sufficient work units (6 available) and calls (8 remaining) for all steps.  
- **No Redundant Expansions**: Avoid expanding groups (e.g., `period_expanded`, `store_expanded`) unless required by missing prerequisites.  
- **Single Use**: Each tool (e.g., `map_lines`) can only be applied once; repeated use will fail.

Current observations and environment feedback always override this skill.