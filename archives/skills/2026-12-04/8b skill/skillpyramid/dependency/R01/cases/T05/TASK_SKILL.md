# Reporting-Line Assignment with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding necessary groups, loading the dictionary, and mapping source rows to reporting lines for financial reporting workflows.

## Possible Strategies
1. **Index Accounts**: Build the batch index linking source accounts to supplier record keys using `index_accounts`.
2. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary` to enable mapping.
3. **Expand Account Group**: Open the exposed account group using `expand_account` to materialize source data.
4. **Map Lines**: Assign reporting lines to original postings using `map_lines` with the dictionary and expanded groups.
5. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **Group Expansion Precedence**: `expand_account` must precede `map_lines` to ensure source data availability (from `dependency-r01-r17`).
- **Dictionary Dependency**: `load_dictionary` is required for `map_lines` to function (from `dependency-r01-r15`).
- **Indexing Requirement**: `index_accounts` is necessary to link supplier records to source accounts (from `dependency-r01-r10`).

## Execution Checklist
- **Check Prerequisites**: Confirm `base_worksheet` and `period_expanded` are available from starting_stock.
- **Index Accounts**: Call `index_accounts` to produce `account_index` (costs 1 call, 1 work unit).
- **Load Dictionary**: Use `load_dictionary` to attach the dictionary (costs 1 call, 0 work units).
- **Expand Account**: Execute `expand_account` to generate `account_expanded` (costs 1 call, 1 work unit).
- **Map Lines**: Apply `map_lines` to create `mapped_rows` (costs 1 call, 1 work unit).
- **Publish**: Submit the worksheet with `publish` once `mapped_rows` is confirmed (costs 1 call, 0 work units).

## Cautions
- **Prerequisite Failures**: Missing `account_index` or `dictionary_attached` will void the order.
- **Single-Use Constraints**: Each tool (e.g., `expand_account`, `map_lines`) can only be used once.
- **Work Unit Limits**: Ensure sufficient work units (5 available) for indexing, expanding, and mapping.
- **Group Order**: Expand `account` before `map_lines` to avoid premature failures.

Current observations and environment feedback always override this skill.