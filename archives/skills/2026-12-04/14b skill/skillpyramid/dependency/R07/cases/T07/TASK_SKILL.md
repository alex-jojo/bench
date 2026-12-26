# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver original postings with reporting lines assigned to each source account (`mapped_rows`).

## Possible Strategies
Use the `map_lines` tool to assign reporting lines, leveraging pre-existing account and period expansions. Ensure prerequisites like `dictionary_attached` and `source_rows` are met through sequential processing.

## Retrieved Lessons
- **dependency-r07-r10**: Reporting-line assignment workflow pattern: `index_accounts` → `expand_store` → `map_lines` → `publish` when `account_expanded` and `period_expanded` are available.
- **hierarchical-data-materialization-workflow**: Sequential group expansion and indexing are required for mapping operations.
- **dependency-r07-r05**: `map_lines` requires `source_rows` (from `expand_store`) and `account_index` (from `index_accounts`).

## Execution Checklist
1. **Load Dictionary**: If `dictionary_attached` is missing, use `load_dictionary` to attach the account dictionary (required for `index_accounts`).
2. **Index Accounts**: Run `index_accounts` to link source accounts to supplier records (requires `dictionary_attached`).
3. **Expand Store**: Execute `expand_store` to expose `source_rows` (prerequisite for `map_lines`).
4. **Map Lines**: Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
5. **Publish**: Submit the worksheet via `publish` once `mapped_rows` is available.

## Cautions
- Ensure `dictionary_attached` is available before running `index_accounts` (failure to do so voids the candidate).
- Verify `source_rows` are accessible via `expand_store` before mapping.
- Avoid redundant operations: `aggregate` and `expand_period` are irrelevant for this deliverable.
- Resource constraints: This sequence uses 4 work units (max allowed) and 4 calls (within remaining 6).

Current observations and environment feedback always override this skill.