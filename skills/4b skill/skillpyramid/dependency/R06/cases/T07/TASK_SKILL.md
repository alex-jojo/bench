# Mapping Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to each source account through indexed and expanded worksheet data, producing the required `mapped_rows` output.

## Possible Strategies
1. **Expand Store Group**: Unlock store-level data to enable mapping.
2. **Build Account Index**: Link source accounts to supplier records for accurate mapping.
3. **Map Lines**: Assign reporting lines using the account index and store data.
4. **Publish**: Submit the worksheet once all prerequisites are met.

## Retrieved Lessons
- **Group-Oriented Workflow**: Expand groups (store) first, then index accounts, then map lines (group-oriented-workflow-for-worksheet-preparation).
- **Report Line Assignment**: `map_lines` requires `period_expanded`, `store_expanded`, and `account_index` (dependency-r06-r10).

## Execution Checklist
- **Check for `account_index`**: If missing, run `index_accounts`.
- **Check for `store_expanded`**: If missing, run `expand_store`.
- **Run `map_lines`**: Assign reporting lines using available `account_index` and `store_expanded`.
- **Publish**: Submit the worksheet when `mapped_rows` is produced and no irreversible failures occur.

## Cautions
- Missing `account_index` or `store_expanded` invalidates `map_lines`.
- Ensure `period_expanded` is available (already in starting stock).
- Avoid redundant operations like `aggregate` or `expand_period` as they are unnecessary for this deliverable.
- Publication is only valid when `mapped_rows` is present and no conflicts exist (e.g., overlapping aggregations).

Current observations and environment feedback always override this skill.